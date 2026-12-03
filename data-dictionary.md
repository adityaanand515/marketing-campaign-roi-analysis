# Campaign data dictionary

240 campaign records, 11 source fields, four channels, and 15 themes. Each campaign ID is unique. The file has no missing values. Company-specific text in two theme labels is replaced with sector-neutral wording; IDs, dates, channels, and all numerical inputs are preserved.

| Field | Type | Meaning and treatment |
|---|---|---|
| CampaignID | Text | Campaign identifier; retain as text |
| CampaignName | Text | Campaign theme; repeated names identify a theme rather than a unique campaign |
| StartDate | Date | Campaign start date, YYYY-MM-DD; used for month attribution |
| EndDate | Date | Recorded end date; never precedes the start in this file |
| Channel | Text | Email, Event, Influencer, or Social Media |
| Spend | Decimal | Campaign spend in unspecified dataset currency units |
| LeadsGenerated | Integer | Recorded lead count; uniqueness and attribution rules unspecified |
| Conversions | Integer | Recorded conversion count; does not exceed leads in this file |
| RevenueGenerated | Decimal | Recorded attributed revenue; excludes any explicit cost or margin field |
| Clicks | Integer | Recorded clicks; zero for all Events and not applicable to digital Event metrics |
| Impressions | Integer | Recorded impressions; zero for all Events and not applicable to digital Event metrics |

## Derived measures

- Revenue less spend = RevenueGenerated - Spend. This is not net operating profit.
- Revenue-based ROI = revenue less spend / spend.
- CPA = spend / conversions.
- Lead-to-sale = conversions / leads.
- Digital CTR = clicks / impressions.
- Digital CPC uses non-Event spend in the numerator.
- High-lead/low-sale flag = leads >=3,752 and lead-to-sale <=8.424449%.
- Positive revenue-less-spend indicator = revenue > spend.

Currency, attribution period, lead identity, refunds, product costs, audience segment, and experiment assignment are absent. Do not infer them from the column names.
