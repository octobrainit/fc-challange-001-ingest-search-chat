"""
Script to generate a sample PDF about REITs investments.
Run this once to create the sample PDF for ingestion.
"""

from fpdf import FPDF

def create_reits_guide():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Title Page
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 24)
    pdf.cell(0, 60, "", ln=True)
    pdf.cell(0, 10, "Understanding REITs", ln=True, align="C")
    pdf.set_font("Helvetica", "", 16)
    pdf.cell(0, 10, "A Complete Guide to Real Estate Investment Trusts", ln=True, align="C")
    pdf.cell(0, 20, "", ln=True)
    pdf.set_font("Helvetica", "I", 12)
    pdf.cell(0, 10, "Sample Document for RAG System Demo", ln=True, align="C")

    # Chapter 1
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 10, "Chapter 1: What Are REITs?", ln=True)
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 12)

    content = """A Real Estate Investment Trust (REIT) is a company that owns, operates, or finances income-generating real estate. REITs were created by Congress in 1960 to give all investors the opportunity to benefit from investing in large-scale, diversified portfolios of income-producing real estate.

REITs allow anyone to invest in portfolios of real estate assets the same way they invest in other industries - through the purchase of individual company stock, or through a mutual fund or exchange traded fund (ETF). The stockholders of a REIT earn a share of the income produced through real estate investment without actually having to go out and buy, manage, or finance property.

To qualify as a REIT, a company must comply with certain provisions in the Internal Revenue Code. These requirements include:
- Invest at least 75% of total assets in real estate, cash, or U.S. Treasuries
- Derive at least 75% of gross income from rents, interest on mortgages, or real estate sales
- Pay minimum 90% of taxable income as shareholder dividends each year
- Be an entity taxable as a corporation
- Be managed by a board of directors or trustees
- Have a minimum of 100 shareholders after its first year
- Have no more than 50% of shares held by five or fewer individuals"""

    pdf.multi_cell(0, 6, content)

    # Chapter 2
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 10, "Chapter 2: Types of REITs", ln=True)
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 12)

    content = """There are several types of REITs, each with different characteristics and investment strategies:

EQUITY REITs
Equity REITs own and operate income-producing real estate. They generate revenue primarily through collecting rents on their properties. Equity REITs are the most common type, accounting for about 90% of all REITs. They typically focus on a specific property type such as offices, apartments, warehouses, or retail centers.

MORTGAGE REITs (mREITs)
Mortgage REITs provide financing for income-producing real estate by purchasing or originating mortgages and mortgage-backed securities. They earn income from the interest on these investments. mREITs are more sensitive to interest rate changes than equity REITs.

HYBRID REITs
Hybrid REITs combine the investment strategies of both equity REITs and mortgage REITs. They own properties and hold mortgages, providing diversification across both business models.

PUBLIC NON-LISTED REITs
These REITs are registered with the SEC but do not trade on national stock exchanges. They offer less liquidity but may provide stable dividends.

PRIVATE REITs
Private REITs are not registered with the SEC and do not trade on stock exchanges. They are typically only available to accredited investors."""

    pdf.multi_cell(0, 6, content)

    # Chapter 3
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 10, "Chapter 3: Property Sectors", ln=True)
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 12)

    content = """REITs invest in a wide variety of property types. Here are the major sectors:

RESIDENTIAL
Includes apartment communities, single-family rental homes, student housing, and manufactured homes. Residential REITs benefit from consistent demand for housing.

RETAIL
Encompasses shopping malls, outlet centers, grocery-anchored shopping centers, and freestanding retail. E-commerce has challenged this sector, but experiential retail remains strong.

OFFICE
Includes office buildings in urban and suburban markets. The shift to remote work has impacted this sector, leading to increased focus on premium, amenity-rich properties.

INDUSTRIAL
Warehouses, distribution centers, and logistics facilities. E-commerce growth has driven strong demand for industrial space near population centers.

HEALTHCARE
Includes senior housing, skilled nursing facilities, medical office buildings, and hospitals. Aging demographics support long-term demand.

DATA CENTERS
Facilities that house computing infrastructure. Growing data usage and cloud computing drive demand for data center space.

INFRASTRUCTURE
Includes cell towers, fiber networks, and energy pipelines. The 5G rollout and increasing connectivity needs support this sector.

SELF-STORAGE
Provides storage units for personal and business use. This sector has shown resilience across economic cycles.

HOSPITALITY
Hotels and resorts. This sector is more cyclical and sensitive to travel trends and economic conditions."""

    pdf.multi_cell(0, 6, content)

    # Chapter 4
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 10, "Chapter 4: Benefits of Investing in REITs", ln=True)
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 12)

    content = """REITs offer several advantages for investors:

DIVIDEND INCOME
REITs are required to distribute at least 90% of their taxable income to shareholders annually. This requirement results in higher dividend yields compared to many other stocks. REIT dividends can provide a steady income stream for investors.

DIVERSIFICATION
Adding REITs to a portfolio can improve diversification because real estate often has low correlation with stocks and bonds. This can help reduce overall portfolio volatility and potentially improve risk-adjusted returns.

LIQUIDITY
Unlike direct real estate investments, publicly traded REITs can be bought and sold on stock exchanges during market hours. This provides investors with liquidity similar to other publicly traded securities.

PROFESSIONAL MANAGEMENT
REITs are managed by experienced real estate professionals who handle property acquisition, development, leasing, and maintenance. Investors benefit from this expertise without needing to manage properties themselves.

INFLATION HEDGE
Real estate has historically provided some protection against inflation. Property values and rents tend to increase with inflation, helping to preserve purchasing power.

TRANSPARENCY
Publicly traded REITs are subject to SEC reporting requirements, providing investors with regular financial disclosures and analyst coverage.

ACCESSIBILITY
REITs allow investors to participate in large-scale real estate investments with relatively small amounts of capital. This democratizes access to commercial real estate."""

    pdf.multi_cell(0, 6, content)

    # Chapter 5
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 10, "Chapter 5: Risks and Considerations", ln=True)
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 12)

    content = """While REITs offer many benefits, investors should be aware of potential risks:

INTEREST RATE SENSITIVITY
REITs can be sensitive to interest rate changes. Rising rates can increase borrowing costs and make REIT dividends less attractive compared to bonds. However, rate increases driven by economic growth may also support property fundamentals.

MARKET VOLATILITY
Publicly traded REITs are subject to stock market fluctuations. Share prices can be volatile in the short term, even if underlying property values are stable.

SECTOR-SPECIFIC RISKS
Different property types face unique challenges. For example, retail REITs face e-commerce competition, office REITs face remote work trends, and hospitality REITs are sensitive to travel patterns.

LEVERAGE
REITs typically use debt to finance property acquisitions. High leverage can amplify returns but also increases risk, particularly during economic downturns.

MANAGEMENT QUALITY
REIT performance depends significantly on management decisions regarding acquisitions, dispositions, capital allocation, and property operations.

TAX CONSIDERATIONS
REIT dividends are generally taxed as ordinary income rather than qualified dividends. This can result in higher tax rates for some investors. However, the 199A deduction allows a 20% deduction on REIT dividends for qualifying taxpayers.

ECONOMIC SENSITIVITY
Real estate fundamentals are tied to economic conditions. Recessions can lead to higher vacancy rates, lower rents, and decreased property values."""

    pdf.multi_cell(0, 6, content)

    # Chapter 6
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 10, "Chapter 6: How to Invest in REITs", ln=True)
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 12)

    content = """There are several ways to add REIT exposure to your portfolio:

INDIVIDUAL REIT STOCKS
You can purchase shares of individual publicly traded REITs through a brokerage account. This approach allows you to select specific companies and property types based on your research and investment thesis.

REIT MUTUAL FUNDS
REIT mutual funds invest in a diversified portfolio of REITs, providing broad exposure to the sector. They offer professional management and diversification but charge management fees.

REIT ETFs
Exchange-traded funds that track REIT indexes offer low-cost, diversified exposure to the sector. Popular REIT ETFs track indexes like the FTSE Nareit All Equity REITs Index.

REIT INDEX FUNDS
These passively managed funds aim to replicate the performance of a REIT index at minimal cost.

KEY METRICS TO EVALUATE REITs

Funds From Operations (FFO): A key profitability metric that adds depreciation back to net income, providing a better measure of REIT operating performance.

Adjusted Funds From Operations (AFFO): FFO minus capital expenditures needed to maintain properties, representing cash available for distribution.

Net Asset Value (NAV): The estimated market value of a REIT's properties minus liabilities, providing a measure of intrinsic value.

Dividend Yield: Annual dividends divided by share price, indicating income return.

Debt-to-Equity Ratio: Measures leverage and financial risk.

Occupancy Rates: Percentage of space leased, indicating property performance.

Same-Store NOI Growth: Net operating income growth from properties owned for comparable periods, showing organic growth."""

    pdf.multi_cell(0, 6, content)

    # Chapter 7
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 10, "Chapter 7: Building a REIT Portfolio", ln=True)
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 12)

    content = """Constructing a well-diversified REIT portfolio requires thoughtful consideration:

ALLOCATION STRATEGY
Financial advisors often recommend allocating 5-15% of a diversified portfolio to real estate. The appropriate allocation depends on your investment goals, risk tolerance, and existing real estate exposure.

SECTOR DIVERSIFICATION
Consider spreading investments across different property types to reduce concentration risk. Each sector has different growth drivers and responds differently to economic conditions.

GEOGRAPHIC DIVERSIFICATION
REITs focused on different geographic regions can provide diversification benefits. Some REITs focus on specific markets, while others have national or global portfolios.

QUALITY FOCUS
Look for REITs with strong balance sheets, experienced management teams, high-quality properties, and consistent track records. Quality typically outperforms over long time horizons.

INCOME VS. GROWTH
Some REITs focus on stable, income-producing properties with high dividend yields. Others prioritize growth through development or value-add strategies. Balance income and growth based on your objectives.

VALUATION AWARENESS
Consider valuation metrics like price-to-FFO, price-to-NAV, and dividend yield relative to historical averages and peers. Avoid overpaying for REIT shares.

REBALANCING
Periodically review and rebalance your REIT holdings to maintain your target allocation and sector mix. Market movements can cause portfolio drift over time.

LONG-TERM PERSPECTIVE
Real estate is generally a long-term investment. REITs can be volatile in the short term, but have historically delivered competitive returns over extended periods."""

    pdf.multi_cell(0, 6, content)

    # Conclusion
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 10, "Conclusion", ln=True)
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 12)

    content = """REITs provide an accessible way for investors to add real estate exposure to their portfolios. With their required high dividend payouts, professional management, and liquidity advantages, REITs offer a unique investment vehicle that combines characteristics of both stocks and direct real estate ownership.

However, like all investments, REITs come with risks that investors should understand and evaluate. Interest rate sensitivity, sector-specific challenges, and economic cyclicality can all impact REIT performance.

By understanding the different types of REITs, property sectors, and key evaluation metrics, investors can make informed decisions about incorporating REITs into their investment strategy. Whether through individual REIT stocks, mutual funds, or ETFs, real estate investment trusts offer a valuable tool for portfolio diversification and income generation.

As with any investment decision, consider consulting with a financial advisor to determine if and how REITs fit into your overall financial plan.

This document serves as an educational overview and should not be considered investment advice. All investments involve risk, including the potential loss of principal."""

    pdf.multi_cell(0, 6, content)

    # Save the PDF
    output_path = "sample-reits-guide.pdf"
    pdf.output(output_path)
    print(f"PDF created successfully: {output_path}")
    return output_path

if __name__ == "__main__":
    create_reits_guide()
