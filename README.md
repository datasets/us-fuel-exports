The US exported 8.1 million barrels a day of fuels and other oil products in August 2026, the most since at least 1981 and seven times as much as in 2005. That is on top of its crude oil. This dataset has US exports of propane, diesel, gasoline, jet fuel and other products, every month since January 1981.

## What stands out

- **By volume, propane is the biggest.** The US exported 2 million barrels a day in the first nine months of 2026, against 1.5 million of diesel and 0.8 million of gasoline. In 2005 it was 37,000. A barrel of propane holds less energy than a barrel of diesel, so counted in energy diesel may still lead.
- **2026 brought a jump.** From January to September exports without crude oil were 14% higher than a year earlier. Diesel rose 22% and jet fuel 54%.
- **Exports of products are 1.7 times those of crude**: 7.5 million barrels a day against 4.4 million over the 12 months to September 2026. Most exports of crude oil were banned until December 2015.
- **Gasoline and diesel have no new monthly record.** Gasoline's highest month is still November 2017, at 1.1 million barrels a day. Diesel came within 5,000 barrels a day of its July 2017 record in July 2026.

## Data

`data/monthly.csv`: one row per month, with the total, crude oil, nine products or groups and averages of 12 months. Figures are in thousands of barrels a day. A barrel is 42 US gallons, or 159 litres.

## Caveats

- **These are exports, not exports minus imports.** The US also buys oil and fuel from abroad. The EIA counts shipments to US territories such as Puerto Rico as exports.
- **Propane and ethane are part of `gas_liquids`.** Don't add them to it. Butane is in there too, without a column of its own: about 0.7 million barrels a day in 2026, more than petroleum coke or jet fuel.
- **"Oil products" is wide.** It includes propane, butane and ethane, most of which come from natural gas.
- **Gasoline means finished gasoline.** Components for blending abroad are in `other`, and so are biodiesel and renewable diesel. `diesel` includes heating oil.
- **Blank is not zero.** The series for propane starts in 2004 and for ethane in 2014. A 0 in the early 1980s means less than 500 barrels a day.
- **Recent months can be revised.**

## Source and licence

US Energy Information Administration, [Exports by Product](https://www.eia.gov/dnav/pet/pet_move_exp_dc_nus-z00_mbblpd_m.htm), retrieved 27 December 2026. [Public domain](https://www.eia.gov/about/copyrights_reuse.php). We chose the main products, summed the rest as `other` and worked out averages of 12 months.

See also [US crude oil exports by country](https://datahub.io/core/us-crude-oil-exports), [US gasoline, diesel and jet fuel demand](https://datahub.io/core/us-gasoline-demand) and [US wholesale fuel prices](https://datahub.io/core/us-wholesale-fuel-prices).

## Upkeep

Updated monthly: the EIA publishes at the end of each month with figures for two months earlier, and a job fetches and checks them. Figures quoted here and in the chart text run to September 2026.
