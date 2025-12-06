from rest_framework.views import APIView
from rest_framework.response import Response


class OverviewData(APIView):
    def get(self, request):
        # static fake data
        return Response({
            "kpis": {
                "Revenue": "$12,430",
                "Orders": 231,
                "AOV": "$53.80",
                "Growth": "+12%",
            },

            "timeseries": [
                {"date": "2025-11-01", "revenue": 230},
                {"date": "2025-11-02", "revenue": 280},
                {"date": "2025-11-03", "revenue": 310},
            ]
        })
