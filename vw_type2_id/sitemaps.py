from datetime import datetime, timezone

from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from mplate_decoder.models import Mplate


# When plate pages became noindex.
PLATES_NOINDEX_SINCE = datetime(2026, 12, 27, tzinfo=timezone.utc)


class StaticSitemap(Sitemap):
    def items(self):
        return ['home', 'mplate_decoder:mplate_index',
                'mplate_decoder:mplate_create',
                'mplate_decoder:mplate_metrics',
                'mplate_decoder:mplate_about', 'contact']

    def location(self, item):
        return reverse(item)


class MplateSitemap(Sitemap):
    """Plates, listed only until search engines have seen their noindex.

    Remove this sitemap once they are out of the search results.
    """

    def items(self):
        return Mplate.objects.order_by('id').only(
            'chassis_number_short', 'updated_at')

    def lastmod(self, mplate):
        return max(mplate.updated_at, PLATES_NOINDEX_SINCE)


sitemaps = {'static': StaticSitemap, 'mplates': MplateSitemap}
