---

title: "ledger(1)"
name: "ledger"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ledger/"
description: "ledger – Command-line, double-entry account reporting tool"
---

<p><code>ledger</code> – Command-line, double-entry account reporting tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ledger</code></td> <td>[<var>options</var>] [<var>command</var>] [<var>arguments</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ledger</code> is a command-line accounting tool based on the power and completeness of double-entry accounting. It is only a reporting tool, which means it never modifies your data files, but it does offer a large selection of reports, and different ways to customize them to your needs.</p> <h2>COMMANDS</h2>
<p><code>ledger</code> accepts several top-level commands, each of which generates a different kind of basic report. Most of them accept a <var>report-query</var> argument, in order to determine what should be reported. To understand the syntax of a <var>report-query</var>, see the section on QUERIES. In its most basic form, simply specifying one or more strings produces a report for all accounts containing those strings.</p>
<p>If no command is given, <code>ledger</code> enters a REPL, or command loop, allowing several commands to be executed on the same dataset without reparsing.</p>
<p>The following is a complete list of accepted reporting commands:</p>
<dl> 
<dt><code>accounts</code> [<var>report-query</var>]</dt> 
<dd>List all accounts for postings that match the <var>report-query</var>.</dd>
</dl>
<dl> 
<dt><code>balance</code> [<var>report-query</var>]</dt> 
<dd>Print a balance report showing totals for postings that match <var>report-query</var>, and aggregate totals for parents of those accounts. Options most commonly used with this command are: <dl> 
<dt><code>--basis</code> (<code>-B</code>)</dt> 
<dd>Report in terms of cost basis, not amount or value. This is the only form of report which is guaranteed to always balance to zero, when no <var>report-query</var> is specified. Only show totals for the top-most accounts.</dd> 
<dt><code>--empty</code> (<code>-E</code>)</dt> 
<dd>Show accounts whose total is zero.</dd> 
<dt><code>--flat</code></dt> 
<dd>Rather than display a hierarchical tree, flatten the report to show subtotals for only accounts matching <var>report-query</var>.</dd> 
<dt><code>--no-total</code></dt> 
<dd>Suppress the summary total shown at the bottom of the report.</dd> </dl> <p>The synonyms <code>bal</code> and <code>b</code> are also accepted.</p> </dd> 
<dt><code>budget</code> [<var>report-query</var>]</dt> 
<dd>A special balance report which includes three extra columns: the amount budgeted during the reporting period, how spending differed from the budget, and the percentage of budget spent (exceeds 100% if you go over budget). Note that budgeting requires one or more “periodic transactions” to be defined in your data file(s). See the manual for more information.</dd> 
<dt><code>cleared</code> [<var>report-query</var>]</dt> 
<dd>A special balance report which adds two extra columns: the cleared balance for each account, and the date of the most recent cleared posting in that account. For this accounting to be meaningful, the cleared flag must be set on at least one posting. See the manual for more information.</dd> 
<dt><code>commodities</code> [<var>report-query</var>]</dt> 
<dd>List all commodities for postings matching the <var>report-query</var>.</dd> 
<dt><code>convert</code></dt> 
<dd>Reads data from a CSV (comma-separated values) file and generates <code>ledger</code> transactions.</dd> 
<dt><code>csv</code> [<var>report-query</var>]</dt> 
<dd>Report of postings matching the <var>report-query</var> in CSV format (comma-separated values). Useful for exporting data to a spreadsheet for further analysis or charting.</dd> 
<dt><code>entry</code> [<var>entry-template</var>]</dt> 
<dd>Generate and display a new, properly formatted <code>ledger</code> transaction by comparing the <var>entry-template</var> to the transactions in your data file(s). For more information on draft templates and using this command to quickly create new transactions, see the section ENTRIES. <p>The synonym <code>xact</code> is also accepted.</p> </dd> 
<dt><code>emacs</code> [<var>query</var>]</dt> 
<dd>Output posting and transaction data in a format readily consumed by the Emacs editor, in a series of Lisp forms. This is used by the Emacs ledger-mode to process reporting data from <code>ledger</code>.</dd> 
<dt><code>equity</code> [<var>report-query</var>]</dt> 
<dd>Print a transaction with a series of postings that balance current totals for accounts matching the <var>report-query</var> in a special account called <code>Equity:Opening Balances</code>. The purpose of this report is to close the books for a prior year, while using these equity postings to carry forward those balances.</dd> 
<dt><code>payees</code> [<var>report-query</var>]</dt> 
<dd>List all payees for postings matching the <var>report-query</var>.</dd> 
<dt><code>pricemap</code></dt> 
<dd>Produce a file which can be used to generate a graph with graphviz showing the relationship of commodities in the <code>ledger</code> file.</dd> 
<dt><code>prices</code> [<var>report-query</var>]</dt> 
<dd>Report prices for all commodities in postings matching the <var>report-query</var>. The prices are reported with the granularity of a single day.</dd> 
<dt><code>pricedb</code> [<var>report-query</var>]</dt> 
<dd>Report prices for all commodities in postings matching the <var>report-query</var>. Prices are reported down to the second, using the same format as the ~/.pricedb file.</dd> 
<dt><code>print</code> [<var>report-query</var>]</dt> 
<dd>Print out the full transactions of any matching postings using the same format as they would appear in a data file. This can be used to extract subsets from a <code>ledger</code> file to transfer to other files.</dd> 
<dt><code>push</code> [<var>options</var>]</dt> 
<dd>In the REPL, push a set of command-line <var>options</var>, so that they will apply to all subsequent reports.</dd> 
<dt><code>pop</code></dt> 
<dd>In the REPL, pop any option settings that have been <code>push</code>ed.</dd> 
<dt><code>register</code> [<var>report-query</var>]</dt> 
<dd>List all postings matching the <var>report-query</var>. This is one of the most common commands, and can be used to provide a variety of useful reports. Options most commonly used with this command are:  <dl> 
<dt><code>--average</code> (<code>-A</code>)</dt> 
<dd>Show the running average, rather than a running total.</dd> 
<dt><code>--current</code> (<code>-c</code>)</dt> 
<dd>Don't show postings beyond the present day.</dd> 
<dt><code>--exchange</code> &quot;<var>COMMODITY</var> [, <var>COMMODITY, ...</var>]&quot; (<code>-X</code>)</dt> 
<dd>Render all values in the given <var>commodity</var>, if a price conversion rate can be determined. If multiple commodities are given, values in a listed commodity will remain as-is, and others will be displayed in the first listed commodity they can be converted to. Rates are always displayed relative to the date of the posting they are calculated for. This means a <code>register</code> report is a historical value report. For current values, it may be preferable to use the <code>balance</code> report.</dd> 
<dt><code>--gain</code> (<code>-G</code>)</dt> 
<dd>Show any gains (or losses) in commodity values over time.</dd> 
<dt><code>--head</code> <var>number</var></dt> 
<dd>Only show the top <var>number</var> postings.</dd> 
<dt><code>--historical</code> (<code>-H</code>)</dt> 
<dd>Value commodities at the time of their acquisition.</dd> 
<dt><code>--invert</code></dt> 
<dd>Invert the value of amounts shown.</dd> 
<dt><code>--market</code> (<code>-V</code>)</dt> 
<dd>Show current market values for all amounts. This is determined in a somewhat magical fashion. It is probably more straightforward to use <code>--exchange</code> option.</dd> 
<dt><code>--period</code> <var>time-period</var> (<code>-p</code>)</dt> 
<dd>Show postings only for the given <var>time-period</var>.</dd> 
<dt><code>--related</code> (<code>-r</code>)</dt> 
<dd>Show postings that are related to those that would have been shown. It has the effect of displaying the &quot;other side&quot; of the postings.</dd> 
<dt><code>--sort</code> <var>value-expression</var> (<code>-S</code>)</dt> 
<dd>Sort postings by evaluating the given <var>value-expression</var>. Note that a comma-separated list of expressions is allowed, in which case each sorting term is used in order to determine the final ordering. For example, to search by date and then amount, one would use: <p><code>ledger reg --sort 'date, amount'</code></p> The sort order may be controlled with the '-' sign. For example, to sort in reverse chronological order: <p><code>ledger reg --sort '-date'</code></p> </dd> 
<dt><code>--tail</code> <var>number</var></dt> 
<dd>Only show the last <var>number</var> postings.</dd> 
<dt><code>--uncleared</code> (<code>-U</code>)</dt> 
<dd>Only show uncleared (i.e., recent) postings.</dd> </dl> <p>There are also several grouping options that can be useful:</p>  <dl> 
<dt><code>--by-payee</code> (<code>-P</code>)</dt> 
<dd>Group postings by common payee names.</dd> 
<dt><code>--daily</code> (<code>-D</code>)</dt> 
<dd>Group postings by day.</dd> 
<dt><code>--weekly</code> (<code>-W</code>)</dt> 
<dd>Group postings by week (starting on Sundays).</dd> 
<dt><code>--start-of-week</code> <var>day</var></dt> 
<dd>Set the start of each report grouped by week to the given <var>day</var>.</dd> 
<dt><code>--monthly</code> (<code>-M</code>)</dt> 
<dd>Group postings by month.</dd> 
<dt><code>--quarterly</code></dt> 
<dd>Group postings by fiscal quarter.</dd> 
<dt><code>--yearly</code> (<code>-Y</code>)</dt> 
<dd>Group postings by year.</dd> 
<dt><code>--days-of-week</code></dt> 
<dd>Group postings by the day of the week on which they took place.</dd> 
<dt><code>--subtotal</code> (<code>-s</code>)</dt> 
<dd>Group all postings together. This is very similar to the totals shown by the <code>balance</code> report.</dd> </dl> <p>The synonyms <code>reg</code> and <code>r</code> are also accepted.</p> </dd> 
<dt><code>select</code> [<var>sql-query</var>]</dt> 
<dd>List all postings matching the <var>sql-query</var>. This command allows you to generate SQL-like queries, e.g.: <p><code><code>ledger select date,amount from posts where account=~/Income/</code></code></p> </dd> 
<dt><code>source</code></dt> 
<dd>Parse a journal file and checks it for errors. <code>ledger</code> will return success if no errors are found.</dd> 
<dt><code>stats</code> [<var>report-query</var>]</dt> 
<dd>Provide summary information about all the postings matching <var>report-query</var>. It provides information such as: <ul> <li>Time range of all matching postings</li> <li>Unique payees</li> <li>Unique accounts</li> <li>Postings total</li> <li>Uncleared postings</li> <li>Days since last posting</li> <li>Posts in the last 7 days</li> <li>Posts in the last 30 days</li> <li>Posts this month</li> </ul> </dd> 
<dt><code>xml</code> [<var>report-query</var>]</dt> 
<dd>Output data relating to the current report in XML format. It includes all accounts and commodities involved in the report, plus the postings and the transactions they are contained in. See the manual for more information.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><code>--abbrev-len</code> <var>INT</var></dt> 
<dd>Set the minimum length an account can be abbreviated to if it doesn't fit inside the <b>account-width</b>. If <var>INT</var> is zero, then the account name will be truncated on the right. If <var>INT</var> is greater than <b>account-width</b> then the account will be truncated on the left, with no shortening of the account names in order to fit into the desired width.</dd> 
<dt><code>--account</code> <var>EXPR</var></dt> 
<dd>Prepend <var>EXPR</var> to all accounts reported. That is, the option <code>--account</code> <var>&quot;'Personal'&quot;</var> would tack <var>Personal:</var> and <code>--account</code> <var>&quot;tag('VAT')&quot;</var> would tack the value of the VAT tag to the beginning of every account reported in a <code>balance</code> or <code>register</code> report.</dd> 
<dt><code>--account-width</code> <var>INT</var></dt> 
<dd>Set the width of the account column in the <code>register</code> report to <var>INT</var> characters.</dd> 
<dt><code>--actual</code> (<code>-L</code>)</dt> 
<dd>Report only real transactions, with no automated or virtual transactions used.</dd> 
<dt><code>--add-budget</code></dt> 
<dd>Show only un-budgeted postings.</dd> 
<dt><code>--align-intervals</code></dt> 
<dd>Use the beginning of the reporting period as the start of intervals, rather than the beginning of the week, month, quarter or year.</dd> 
<dt><code>--amount</code> <var>EXPR</var> (<code>-t</code>)</dt> 
<dd>Apply the given value expression to the posting amount. Using <code>--amount</code> <var>EXPR</var> you can apply an arbitrary transformation to the postings.</dd> 
<dt><code>--amount-data</code> (<code>-j</code>)</dt> 
<dd>On a register report print only the dates and amount of postings. Useful for graphing and spreadsheet applications.</dd> 
<dt><code>--amount-width</code> <var>INT</var></dt> 
<dd>Set the width in characters of the amount column in the <code>register</code> report.</dd> 
<dt><code>--anon</code></dt> 
<dd>Anonymize registry output, mostly for sending in bug reports.</dd> 
<dt><code>--ansi</code></dt> 
<dd>Use color if the terminal supports it. Alias for <code>--color</code></dd> 
<dt><code>--args-only</code></dt> 
<dd>Ignore init files and environment variables for the <code>ledger</code> run.</dd> 
<dt><code>--auto-match</code></dt> 
<dd>When generating a ledger transaction from a CSV file using the <code>convert</code> command, automatically match an account from the Ledger journal.</dd> 
<dt><code>--aux-date</code></dt> 
<dd>Show auxiliary dates for all calculations. Alias for <code>--effective</code></dd> 
<dt><code>--average</code> (<code>-A</code>)</dt> 
<dd>Print average values over the number of transactions instead of running totals.</dd> 
<dt><code>--average-lot-prices</code></dt> 
<dd>Report the average price at which each commodity was purchased in a balance report.</dd> 
<dt><code>--balance-format</code> <var>FMT</var></dt> 
<dd>Specify the format to use for the <code>balance</code> report.</dd> 
<dt><code>--base</code></dt> 
<dd>Reduce convertible commodities down the bottom of the conversion, e.g. display time in seconds.</dd> 
<dt><code>--basis</code> (<code>-B</code>)</dt> 
<dd>Report the cost basis on all posting. Alias for <code>--cost</code></dd> 
<dt><code>--begin</code> <var>DATE</var> (<code>-b</code>)</dt> 
<dd>Specify the start <var>DATE</var> of all calculations. Transactions before that date will be ignored.</dd> 
<dt><code>--bold-if</code> <var>EXPR</var></dt> 
<dd>Print the entire line in bold if the given value expression is true.</dd> 
<dt><code>--budget</code></dt> 
<dd>Only display budgeted items. In a <code>register</code> report this displays transaction in the budget, in a balance report this displays accounts in the budget.</dd> 
<dt><code>--budget-format</code> <var>FMT</var></dt> 
<dd>Specify the format to use for the <code>budget</code> report.</dd> 
<dt><code>--by-payee</code> (<code>-P</code>)</dt> 
<dd>Group postings in the register report by common payee names.</dd> 
<dt><code>--check-payees</code></dt> 
<dd>Enable strict and pedantic checking for payees as well as accounts, commodities and tags.</dd> 
<dt><code>--cleared</code> (<code>-C</code>)</dt> 
<dd>Display only cleared postings.</dd> 
<dt><code>--cleared-format</code> <var>FMT</var></dt> 
<dd>Specify the format to use for the <code>cleared</code> report</dd> 
<dt><code>--collapse</code> (<code>-n</code>)</dt> 
<dd>Print only the top level accounts.</dd> 
<dt><code>--collapse-if-zero</code></dt> 
<dd>Collapse the account display only if it has a zero balance.</dd> 
<dt><code>--color</code></dt> 
<dd>Use color if the terminal supports it. Alias for <code>--ansi</code></dd> 
<dt><code>--columns</code> <var>INT</var></dt> 
<dd>Make the <code>register</code> report <var>INT</var> characters wide. By default <code>ledger</code> will use all available columns in your terminal.</dd> 
<dt><code>--cost</code></dt> 
<dd>Report the cost basis on all posting. Alias for <code>--basis</code>.</dd> 
<dt><code>--count</code></dt> 
<dd>Direct <code>ledger</code> to report the number of items when appended to the <code>commodities</code>, <code>accounts</code> or <code>payees</code> commands.</dd> 
<dt><code>--csv-format</code> <var>FMT</var></dt> 
<dd>Format <code>csv</code> report according to <var>FMT</var>.</dd> 
<dt><code>--current</code> (<code>-c</code>)</dt> 
<dd>Shorthand for <code>--limit</code> <var>'date &lt;= today'</var>.</dd> 
<dt><code>--daily</code> (<code>-D</code>)</dt> 
<dd>Shorthand for <code>--period</code> <var>daily</var>.</dd> 
<dt><code>--date</code> <var>EXPR</var></dt> 
<dd>Transform the date of the transaction using <var>EXPR</var>.</dd> 
<dt><code>--date-format</code> <var>DATEFMT</var> (<code>-y</code>)</dt> 
<dd>Print dates using <var>DATEFMT</var>. Refer to <a href="/docs/linux/man/3-strftime/">strftime</a>(3) for details on the format string syntax.</dd> 
<dt><code>--datetime-format</code> <var>DATETIMEFMT</var></dt> 
<dd>Print datetimes using <var>DATETIMEFMT</var>. Refer to <a href="/docs/linux/man/3-strftime/">strftime</a>(3) for details on the format string syntax.</dd> 
<dt><code>--date-width</code> <var>INT</var></dt> 
<dd>Specify the width, in characters, of the date column in the <code>register</code> report.</dd> 
<dt><code>--day-break</code></dt> 
<dd>Break up <code>register</code> report of timelog entries that span multiple days by day.</dd> 
<dt><code>--days-of-week</code></dt> 
<dd>Group transactions by the days of the week. Alias for <code>--dow</code>.</dd> 
<dt><code>--dc</code></dt> 
<dd>Display register or balance in debit/credit format If you use <code>--dc</code> with either the <code>register</code> or <code>balance</code> commands, you will now get separate columns for debits and credits.</dd> 
<dt><code>--debug</code> <var>STR</var></dt> 
<dd>If <code>ledger</code> has been built with debug options this will provide extra data during the run.</dd> 
<dt><code>--decimal-comma</code></dt> 
<dd>Direct <code>ledger</code> to parse journals using the European standard comma as decimal separator, vice a period.</dd> 
<dt><code>--depth</code> <var>INT</var></dt> 
<dd>Limit the depth of displayed accounts in balance and register reports. Any accounts of greater depth are folded into their parent at the specified level. For example with <code>--depth</code> <var>2</var> the account <b>Expenses:Entertainment:Dining</b> would be folded into <b>Expenses:Entertainment</b> for display. Importantly, this is a display predicate, which means it only affects display, not the total calculations.</dd> 
<dt><code>--detail</code></dt> 
<dd>Related to <code>convert</code> command. Synonym to <code>--rich-data</code> option.</dd> 
<dt><code>--deviation</code></dt> 
<dd>Report each posting's deviation from the average. It is only meaningful in the <code>register</code> and <code>prices</code> reports.</dd> 
<dt><code>--display</code> <var>EXPR</var> (<code>-d</code>)</dt> 
<dd>Display lines that satisfy the expression <var>EXPR</var>.</dd> 
<dt><code>--display-amount</code> <var>EXPR</var></dt> 
<dd>Apply a transformation to the <i>displayed</i> amount. This occurs after calculations occur.</dd> 
<dt><code>--display-total</code> <var>EXPR</var></dt> 
<dd>Apply a transformation to the <i>displayed</i> total. This occurs after calculations occur.</dd> 
<dt><code>--dow</code></dt> 
<dd>Group transactions by the days of the week. Alias for <code>--days-of-week</code>.</dd> 
<dt><code>--download</code></dt> 
<dd>Cause quotes to be automagically downloaded, as needed, by running a script named <i>getquote</i> and expecting that script to return a value understood by <code>ledger</code>. A sample implementation of a <i>getquote</i> script, implemented in Perl, is provided in the distribution. Downloaded quote price are then appended to the price database, usually specified using the environment variable <code>LEDGER_PRICE_DB</code>.</dd> 
<dt><code>--effective</code></dt> 
<dd>Show auxiliary dates for all calculations. Alias for <code>--aux-date</code>.</dd> 
<dt><code>--empty</code> (<code>-E</code>)</dt> 
<dd>Include empty accounts in report.</dd> 
<dt><code>--end</code> <var>DATE</var> (<code>-e</code>)</dt> 
<dd>Constrain the report so that transactions on or after <var>DATE</var> are not considered.</dd> 
<dt><code>--equity</code></dt> 
<dd>Related to the <code>equity</code> command. Gives current account balances in the form of a register report.</dd> 
<dt><code>--exact</code></dt> 
<dd>Report beginning and ending of periods by the date of the first and last posting occurring in that period.</dd> 
<dt><code>--exchange</code> &quot;<var>COMMODITY</var> [, <var>COMMODITY, ...</var>]&quot; (<code>-X</code>)</dt> 
<dd>Display values in terms of the given <var>COMMODITY</var>. If multiple commodities are given, values in a listed commodity will remain as-is, and others will be displayed in the first listed commodity they can be converted to.</dd> 
<dt><code>--file</code> <var>FILE</var> (<code>-f</code>)</dt> 
<dd>Read journal data from <var>FILE</var>.</dd> 
<dt><code>--first</code> <var>INT</var></dt> 
<dd>Print the first <var>INT</var> entries. Opposite of <code>--last</code> <var>INT</var>. Alias for <code>--head</code>.</dd> 
<dt><code>--flat</code></dt> 
<dd>Force the full names of accounts to be used in the balance report. The balance report will not use an indented tree.</dd> 
<dt><code>--force-color</code></dt> 
<dd>Output TTY color codes even if the TTY doesn't support them. Useful for TTYs that don't advertise their capabilities correctly.</dd> 
<dt><code>--force-pager</code></dt> 
<dd>Force <code>ledger</code> to paginate its output.</dd> 
<dt><code>--forecast-while</code> <var>EXPR</var></dt> 
<dd>Continue forecasting while <var>VEXPR</var> is true. Alias for <code>--forecast</code>.</dd> 
<dt><code>--forecast-years</code> <var>INT</var></dt> 
<dd>Forecast at most <var>INT</var> years into the future.</dd> 
<dt><code>--format</code> <var>FMT</var> (<code>-F</code>)</dt> 
<dd>Use the given format string <var>FMT</var> to print output.</dd> 
<dt><code>--gain</code> (<code>-G</code>)</dt> 
<dd>Report net gain or loss for commodities that have a price history.</dd> 
<dt><code>--generated</code></dt> 
<dd>Include auto-generated postings (such as those from automated transactions) in the report, in cases where you normally wouldn't want them.</dd> 
<dt><code>--group-by</code> <var>EXPR</var></dt> 
<dd>Group transaction together in the <code>register</code> report. <var>EXPR</var> can be anything, although most common would be <var>payee</var> or <var>commodity</var>. The <code>tag</code>() function is also useful here.</dd> 
<dt><code>--group-title-format</code> <var>FMT</var></dt> 
<dd>Set the format for the headers that separate reports section of a grouped report. Only has effect with a <code>--group-by</code> <var>EXPR</var> register report.</dd> 
<dt><code>--hashes</code> <var>ALGO</var></dt> 
<dd>Record the hash of each transaction in a <var>Hash</var> metadata value, according to the hashing algorithm given by the <var>ALGO</var> argument. Supported algorithms are <var>sha512</var> or <var>sha512_half</var> where both use SHA512, but the latter only stores the first half of the hash value. <p>If a <var>Hash</var> metadata value is explicitly provided and does not match what would have been generated, an error is reported. Hashes depend on previous entries, such that setting a single hash value is sufficient to guarantee the shape of the entire history leading up to that entry.</p> </dd> 
<dt><code>--head</code> <var>INT</var></dt> 
<dd>Print the first <var>INT</var> entries. Opposite of <code>--tail</code> <var>INT</var>. Alias for <code>--first</code></dd> 
<dt><code>--help</code></dt> 
<dd>Print this man page.</dd> 
<dt><code>--immediate</code></dt> 
<dd>Evaluate calculations immediately rather than lazily.</dd> 
<dt><code>--import</code> <var>FILE</var></dt> 
<dd>Import <var>FILE</var> as Python module.</dd> 
<dt><code>--init-file</code> <var>FILE</var> (<code>-i</code>)</dt> 
<dd>Read <var>FILE</var> before any other <code>ledger</code> file. This file may not contain any postings, but it may contain option settings. To specify options in the init file, use the same syntax as the command-line, but put each option on its own line.</dd> 
<dt><code>--inject</code> <var>STR</var></dt> 
<dd>Use <var>STR</var> amounts in calculations. In case you know what amount a transaction should be, but the actual transaction has the wrong value you can use metadata <var>STR</var> to specify the expected amount.</dd> 
<dt><code>--input-date-format</code> <var>DATEFMT</var></dt> 
<dd>Specify the input date format for journal entries.</dd> 
<dt><code>--invert</code></dt> 
<dd>Change the sign of all reported values.</dd> 
<dt><code>--last</code> <var>INT</var>.</dt> 
<dd>Report only the last <var>INT</var> entries. Opposite of <code>--first</code> <var>INT</var>. Only useful on a register report. Alias for <code>--tail</code>.</dd> 
<dt><code>--leeway</code> <var>INT</var> (<code>-Z</code>)</dt> 
<dd>Alias for <code>--price-exp</code>.</dd> 
<dt><code>--limit</code> <var>EXPR</var> (<code>-l</code>)</dt> 
<dd>Limit postings in calculations.</dd> 
<dt><code>--lisp-date-format</code> <var>FORMAT</var></dt> 
<dd>Specify the format for dates in lisp output. The default uses the Emacs Lisp time format. Other options are ‘<code>seconds</code>’ (Unix epoch seconds) or a strftime format string like ‘<code>%Y-%m-%d</code>’.</dd> 
<dt><code>--lot-dates</code></dt> 
<dd>Report the date on which each commodity in a balance report was purchased.</dd> 
<dt><code>--lot-notes</code></dt> 
<dd>Report the tag attached to each commodity in a balance report.</dd> 
<dt><code>--lot-prices</code></dt> 
<dd>Report the price at which each commodity in a balance report was purchased.</dd> 
<dt><code>--lots</code></dt> 
<dd>Report the date and price at which each commodity was purchased in a balance report.</dd> 
<dt><code>--lots-actual</code></dt> 
<dd>Preserve the uniqueness of commodities so they aren't merged during reporting without printing the lot annotations.</dd> 
<dt><code>--market</code> (<code>-V</code>)</dt> 
<dd>Use the latest market value for all commodities.</dd> 
<dt><code>--master-account</code> <var>STR</var></dt> 
<dd>Prepend all account names with <var>STR</var></dd> 
<dt><code>--meta</code> <var>STR</var></dt> 
<dd>In the register report, prepend the transaction with the value of the given tag <var>STR</var>.</dd> 
<dt><code>--meta-width</code> <var>INT</var></dt> 
<dd>Specify the width of the Meta column used for the <code>--meta</code> <var>TAG</var> options.</dd> 
<dt><code>--monthly</code> (<code>-M</code>)</dt> 
<dd>Shorthand for <code>--period</code> <var>monthly</var>.</dd> 
<dt><code>--no-aliases</code></dt> 
<dd>Aliases are completely ignored.</dd> 
<dt><code>--no-color</code></dt> 
<dd>Suppress any color TTY output.</dd> 
<dt><code>--no-pager</code></dt> 
<dd>Disables the pager on TTY output.</dd> 
<dt><code>--no-revalued</code></dt> 
<dd>Stop <code>ledger</code> from showing &lt;Revalued&gt; postings.</dd> 
<dt><code>--no-rounding</code></dt> 
<dd>Don't output &quot;<code>&lt;Adjustment&gt;</code>&quot; postings. Note that this will cause the running total to often not add up! Its main use is for <code>--amount-data</code> (<code>-j</code>) and <code>--total-data</code> (<code>-J</code>) reports.</dd> 
<dt><code>--no-titles</code></dt> 
<dd>Suppress the output of group titles.</dd> 
<dt><code>--no-total</code></dt> 
<dd>Suppress printing the final total line in a balance report.</dd> 
<dt><code>--now</code> <var>DATE</var></dt> 
<dd>Use <var>DATE</var> as the current date. This affects the output when using <code>--period</code>, <code>--begin</code>, <code>--end</code>, or <code>--current</code> to decide which dates lie in the past or future.</dd> 
<dt><code>--only</code> <var>EXPR</var></dt> 
<dd>This is a postings predicate that applies after certain transforms have been executed, such as periodic gathering.</dd> 
<dt><code>--options</code></dt> 
<dd>Display the options in effect for this <code>ledger</code> invocation, along with their values and the source of those values.</dd> 
<dt><code>--output</code> <var>FILE</var> (<code>-o</code>)</dt> 
<dd>Redirect the output of <code>ledger</code> to <var>FILE</var>.</dd> 
<dt><code>--pager</code> <var>STR</var></dt> 
<dd>Use <var>STR</var> as the pager program.</dd> 
<dt><code>--payee</code></dt> 
<dd>Sets a value expression for formatting the payee. In the <code>register</code> report this prevents the second entry from having a date and payee for each transaction.</dd> 
<dt><code>--payee-width</code> <var>INT</var></dt> 
<dd>Set the number of columns dedicated to the payee in the register report to <var>INT</var>.</dd> 
<dt><code>--pedantic</code></dt> 
<dd>Accounts, tags or commodities not previously declared will cause errors.</dd> 
<dt><code>--pending</code></dt> 
<dd>Use only postings that are marked pending.</dd> 
<dt><code>--percent</code> (<code>-%</code>)</dt> 
<dd>Calculate the percentage value of each account in a balance reports. Only works for account that have a single commodity.</dd> 
<dt><code>--period</code> <var>PERIOD</var> (<code>-p</code>)</dt> 
<dd>Define a period expression that sets the time period during which transactions are to be accounted. For a <code>register</code> report only the transactions that satisfy the period expression with be displayed. For a balance report only those transactions will be accounted in the final balances.</dd> 
<dt><code>--period-sort</code></dt> 
<dd>Sort the posting within transactions using the given value expression.</dd> 
<dt><code>--permissive</code></dt> 
<dd>Quiet balance assertions.</dd> 
<dt><code>--pivot</code> <var>TAG</var></dt> 
<dd>Produce a balance pivot report &quot;around&quot; the given <var>TAG</var>.</dd> 
<dt><code>--plot-amount-format</code> <var>FMT</var></dt> 
<dd>Define the output format for an amount data plot.</dd> 
<dt><code>--plot-total-format</code> <var>FMT</var></dt> 
<dd>Define the output format for a total data plot.</dd> 
<dt><code>--prepend-format</code> <var>FMT</var></dt> 
<dd>Prepend <var>FMT</var> to every line of the output.</dd> 
<dt><code>--prepend-width</code> <var>INT</var></dt> 
<dd>Reserve <var>INT</var> spaces at the beginning of each line of the output.</dd> 
<dt><code>--price</code> (<code>-I</code>)</dt> 
<dd>Use the price of the commodity purchase for performing calculations.</dd> 
<dt><code>--price-db</code> <var>FILE</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--price-exp</code> <var>INT</var> (<code>-Z</code>)</dt> 
<dd>Set the expected freshness of price quotes, in <var>INT</var> hours. That is, if the last known quote for any commodity is older than this value, and if <code>--download</code> is being used, then the Internet will be consulted again for a newer price. Otherwise, the old price is still considered to be fresh enough. Alias for <code>--leeway</code>.</dd> 
<dt><code>--prices-format</code> <var>FMT</var></dt> 
<dd>Set the format for the <code>prices</code> report.</dd> 
<dt><code>--pricedb-format</code> <var>FMT</var></dt> 
<dd>Set the format expected for the historical price file.</dd> 
<dt><code>--primary-date</code></dt> 
<dd>Show primary dates for all calculations. Alias for <code>--actual-dates</code></dd> 
<dt><code>--quantity</code> (<code>-O</code>)</dt> 
<dd>Report commodity totals (this is the default).</dd> 
<dt><code>--quarterly</code></dt> 
<dd>Shorthand for <code>--period</code> <var>quarterly</var>.</dd> 
<dt><code>--raw</code></dt> 
<dd>In the <code>print</code> report, show transactions using the exact same syntax as specified by the user in their data file. Don't do any massaging or interpreting. Can be useful for minor cleanups, like just aligning amounts.</dd> 
<dt><code>--real</code> (<code>-R</code>)</dt> 
<dd>Account using only real transactions ignoring virtual and automatic transactions.</dd> 
<dt><code>--recursive-aliases</code></dt> 
<dd>Causes <code>ledger</code> to try to expand aliases recursively, i.e. try to expand the result of an earlier expansion again, until no more expansions apply.</dd> 
<dt><code>--register-format</code> <var>FMT</var></dt> 
<dd>Define the output format for the <code>register</code> report.</dd> 
<dt><code>--related</code> (<code>-r</code>)</dt> 
<dd>In a register report show the related account. This is the other <i>side</i> of the transaction.</dd> 
<dt><code>--related-all</code></dt> 
<dd>Show all postings in a transaction, similar to <code>--related</code> but show both sides of each transaction.</dd> 
<dt><code>--revalued</code></dt> 
<dd>Report discrepancy in values for manual reports by inserting &lt;Revalued&gt; postings. This is implied when using the <code>--exchange</code> (<code>-X</code>) or <code>--market</code> (<code>-V</code>) option.</dd> 
<dt><code>--revalued-only</code></dt> 
<dd>Show only &lt;Revalued&gt; postings.</dd> 
<dt><code>--revalued-total</code></dt> 
<dd>Display the sum of the revalued postings as the running total, which serves to show unrealized capital in a gain/losses report.</dd> 
<dt><code>--rich-data</code></dt> 
<dd>When generating a ledger transaction from a CSV file using the <code>convert</code> command, add CSV, Imported, and UUID meta-data.</dd> 
<dt><code>--seed</code> <var>INT</var></dt> 
<dd>Set the random seed to <var>INT</var> for the <code>generate</code> command. Used as part of development testing.</dd> 
<dt><code>--script</code> <var>FILE</var></dt> 
<dd>Execute a <code>ledger</code> script.</dd> 
<dt><code>--sort</code> <var>EXPR</var> (<code>-S</code>)</dt> 
<dd>Sort the register report based on the value expression <var>EXPR</var>.</dd> 
<dt><code>--sort-xacts</code></dt> 
<dd>Sort the posting within transactions using the given value expression.</dd> 
<dt><code>--start-of-week</code> <var>STR</var></dt> 
<dd>Use <var>STR</var> as the particular day of the week to start when using the <code>--weekly</code> option. <var>STR</var> can be day names, their abbreviations like &quot;Mon&quot;, or the weekday number starting at 0 for Sunday.</dd> 
<dt><code>--sort-all</code></dt> 
<dd>Sort all accounts and commodities.</dd> 
<dt><code>--strict</code></dt> 
<dd>Accounts, tags or commodities not previously declared will cause warnings.</dd> 
<dt><code>--subtotal</code> (<code>-s</code>)</dt> 
<dd>Report register as a single subtotal.</dd> 
<dt><code>--tail</code> <var>INT</var></dt> 
<dd>Report only the last <var>INT</var> entries. Only useful on a register report. Alias for <code>--last</code> <var>INT</var></dd> 
<dt><code>--time-colon</code></dt> 
<dd>Display the value for commodities based on seconds as hours and minutes. Thus 8100s will be displayed as 2:15h instead of 2.25h.</dd> 
<dt><code>--time-report</code></dt> 
<dd>Add two columns to the <code>balance</code> report to show the earliest checkin and checkout times for timelog entries.</dd> 
<dt><code>--total</code> <var>EXPR</var> (<code>-T</code>)</dt> 
<dd>Define a value expression used to calculate the total in reports.</dd> 
<dt><code>--total-data</code> (<code>-J</code>)</dt> 
<dd>Show only dates and totals to format the output for plots.</dd> 
<dt><code>--total-width</code> <var>INT</var></dt> 
<dd>Set the width of the total field in the register report.</dd> 
<dt><code>--trace</code> <var>INT</var></dt> 
<dd>Enable tracing. The <var>INT</var> specifies the level of trace desired.</dd> 
<dt><code>--truncate</code> <var>STR</var></dt> 
<dd>Indicates how truncation should happen when the contents of columns exceed their width. Valid arguments for <var>STR</var> are <var>leading</var>, <var>middle</var>, and <var>trailing</var>. The default is smarter than any of these three, as it considers sub-names within the account name (that style is called &quot;abbreviate&quot;).</dd> 
<dt><code>--unbudgeted</code></dt> 
<dd>Show only un-budgeted postings.</dd> 
<dt><code>--uncleared</code> (<code>-U</code>)</dt> 
<dd>Use only uncleared transactions in calculations and reports.</dd> 
<dt><code>--unrealized</code></dt> 
<dd>Show generated unrealized gain and loss accounts in the balance report.</dd> 
<dt><code>--unrealized-gains</code></dt> 
<dd>Allow the user to specify what account name should be used for unrealized gains. Defaults to <b>Equity:Unrealized Gains</b>. Often set in one's init file to change the default.</dd> 
<dt><code>--unrealized-losses</code></dt> 
<dd>Allow the user to specify what account name should be used for unrealized losses. Defaults to <b>Equity:Unrealized Losses</b>. Often set in one's init file to change the default.</dd> 
<dt><code>--unround</code></dt> 
<dd>Perform all calculations without rounding and display results to full precision.</dd> 
<dt><code>--values</code></dt> 
<dd>Show the values used by each tag when used in combination with the <code>tags</code> command.</dd> 
<dt><code>--value-expr</code> <var>EXPR</var></dt> 
<dd>Set a global value expression annotation.</dd> 
<dt><code>--verbose</code></dt> 
<dd>Print detailed information on the execution of <code>ledger</code>.</dd> 
<dt><code>--verify</code></dt> 
<dd>Enable additional assertions during run-time. This causes a significant slowdown. When combined with <code>--debug</code> <var>CODE</var> <code>ledger</code> will produce memory trace information.</dd> 
<dt><code>--verify-memory</code></dt> 
<dd>Verify that every constructed object is properly destructed. This is for debugging purposes only.</dd> 
<dt><code>--version</code></dt> 
<dd>Print version information and exit.</dd> 
<dt><code>--weekly</code> (<code>-W</code>)</dt> 
<dd>Shorthand for <code>--period</code> <var>weekly</var>.</dd> 
<dt><code>--wide</code> (<code>-w</code>)</dt> 
<dd>Assume 132 columns instead of the TTY width.</dd> 
<dt><code>--yearly</code> (<code>-Y</code>)</dt> 
<dd>Shorthand for <code>--period</code> <var>yearly</var>.</dd>
</dl> <h2>PRE-COMMANDS</h2>
<p>Pre-commands are useful when you aren't sure how a command or option will work. The difference between a pre-command and a regular command is that pre-commands ignore the journal data file completely, nor is the user's init file read.</p>
<dl> 
<dt><code>args</code> / <code>query</code></dt> 
<dd>Evaluate the given arguments and report how <code>ledger</code> interprets it against the following model transaction: <pre>2004/05/27 Book Store
    ; This note applies to all postings. :SecondTag:
    Expenses:Books                 20 BOOK @ $10
    ; Metadata: Some Value
    ; Typed:: $100 + $200
    ; :ExampleTag:
    ; Here follows a note describing the posting.
    Liabilities:MasterCard        $-200.00</pre> </dd> 
<dt><code>eval</code></dt> 
<dd>Evaluate the given value expression against the model transaction.</dd> 
<dt><code>format</code></dt> 
<dd>Print details of how <code>ledger</code> uses the given formatting description and apply it against a model transaction.</dd> 
<dt><code>parse</code> / <code>expr</code></dt> 
<dd>Print details of how <code>ledger</code> uses the given value expression description and apply it against a model transaction.</dd> 
<dt><code>generate</code></dt> 
<dd>Randomly generates syntactically valid <code>ledger</code> data from a seed. Used by the GenerateTests harness for development testing.</dd> 
<dt><code>period</code></dt> 
<dd>Evaluate the given period and report how <code>ledger</code> interprets it.</dd> 
<dt><code>template</code></dt> 
<dd>Shows the insertion template that the <code>xact</code> command generates. This is a debugging command.</dd>
</dl> <h2>QUERIES</h2>
<p>The syntax for reporting queries can get somewhat complex. It is a series of query terms with an implicit OR operator between them. The following terms are accepted:</p>
<dl> 
<dt><var>regex</var></dt> 
<dd>A bare string is taken as a regular expression (PCRE) matching the full account name. Thus, to report the current balance for all assets and liabilities, you would use:  <p><code>ledger bal asset liab</code></p> </dd> 
<dt><code>payee</code> <var>regex</var> (<code>@</code><var>regex</var>)</dt> 
<dd>Query on the payee, rather than the account.</dd> 
<dt><code>tag</code> <var>regex</var> (<code>%</code><var>regex</var>)</dt> 
<dd>Query on tags.</dd> 
<dt><code>note</code> <var>regex</var> (<code>=</code><var>regex</var>)</dt> 
<dd>Query on anything found in an item's note.</dd> 
<dt><code>code</code> <var>regex</var> (<code>#</code><var>regex</var>)</dt> 
<dd>Query on the xact's optional code (which can be any string the user wishes).</dd> 
<dt><var>term</var> <code>and</code> <var>term</var></dt> 
<dd>Query terms are joined by an implicit OR operator. You can change this to AND by using the <code>and</code> keyword. For example, to show food expenditures occurring at Shakee's Pizza, you could say:  <p><code><code>ledger reg food and @Shakee</code></code></p> </dd> 
<dt><var>term</var> <code>or</code> <var>term</var></dt> 
<dd>When you wish to be more explicit, use the OR operator.</dd> 
<dt><code>show</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>not</code> <var>term</var></dt> 
<dd>Reverse the logical meaning of the following term. This can be used with parentheses to great effect:  <p><code><code>ledger reg food and @Shakee and not dining</code></code></p> </dd> 
<dt>( <var>term</var> )</dt> 
<dd>If you wish to mix OR and AND operators, it is often helpful to surround logical units with parentheses. <b>NOTE</b>: Because of the way some shells interpret parentheses, you should always escape them:  <p><code><code>ledger bal \( assets or liab \) and not food</code></code></p> </dd>
</dl> <h2>EXPRESSIONS</h2>
<dl> 
<dt><code>abs</code>(<var>value</var>)</dt> 
<dd>Return the absolute value of the given <var>value</var>.</dd> 
<dt><b>account</b></dt> 
<dd>Return the posting's account.</dd> 
<dt><b>account_base</b></dt> 
<dd>Return the base account, i.e. everything after the last account delimiter ':'.</dd> 
<dt><b>actual</b></dt> 
<dd>Return true if the transaction is real, i.e not an automated or virtual transaction, false otherwise.</dd> 
<dt><b>amount</b></dt> 
<dd>Return the amount of the posting.</dd> 
<dt><b>amount_expr</b></dt> 
<dd>Return the calculated amount of the posting according to the <code>--amount</code> option.</dd> 
<dt><code>ansify_if</code>(<var>value</var>, <var>color</var>, <var>bool</var>)</dt> 
<dd>Render the given <var>value</var> as a string, applying the proper ANSI escape codes to display it in the given <var>color</var> if <var>bool</var> is true. It typically checks the value of the option <code>--color</code>, for example: <p><code><code>ansify_if(amount, blue</code>, <code>options.color)</code></code></p> </dd> 
<dt><b>beg_line</b></dt> 
<dd>Line number where entry for posting begins.</dd> 
<dt><b>beg_pos</b></dt> 
<dd>Character position where entry for posting begins.</dd> 
<dt><code>ceiling</code>(<var>value</var>)</dt> 
<dd>Return the next integer of <var>value</var> toward +infinity.</dd> 
<dt><b>cleared</b></dt> 
<dd>Return true if the posting was cleared, false otherwise.</dd> 
<dt><b>code</b></dt> 
<dd>Return the transaction code, the string between the parenthesis after the date.</dd> 
<dt><code>commodity</code>(<var>value</var>)</dt> 
<dd>Return the commodity of <var>value</var> or the posting amount when <var>value</var> was not specified.</dd> 
<dt><b>date</b></dt> 
<dd>Return the date of the posting.</dd> 
<dt><b>end_line</b></dt> 
<dd>Line number where entry for posting ends.</dd> 
<dt><b>end_pos</b></dt> 
<dd>Character position where entry for posting ends.</dd> 
<dt><code>floor</code>(<var>value</var>)</dt> 
<dd>Return the next integer of <var>value</var> toward -infinity.</dd> 
<dt><b>filename</b></dt> 
<dd>The name of the <code>ledger</code> data file from whence the posting came.</dd> 
<dt><code>format</code>(<var>string</var>)</dt> 
<dd>Evaluate <var>string</var> as format just like the <code>--format</code> option.</dd> 
<dt><code>format_date</code>(<var>date</var>, <var>format</var>)</dt> 
<dd>Return the <var>date</var> as a string using <var>format</var>. Refer to <a href="/docs/linux/man/3-strftime/">strftime</a>(3) for format string details.</dd> 
<dt><code>format_datetime</code>(<var>datetime</var>, <var>format</var>)</dt> 
<dd>Return the <var>datetime</var> as a string using <var>format</var>. Refer to <a href="/docs/linux/man/3-strftime/">strftime</a>(3) for format string details.</dd> 
<dt><code>get_at</code>(<var>seq</var>, <var>index</var>)</dt> 
<dd>Return value at <var>index</var> from <var>seq</var>. Used internally to construct different reports.</dd> 
<dt><code>has_meta</code>(<var>tag</var>)</dt> 
<dd>Return true if the posting has metadata named <var>tag</var>, false otherwise.</dd> 
<dt><code>has_tag</code>(<var>tag</var>)</dt> 
<dd>Return true if the posting has metadata named <var>tag</var>, false otherwise.</dd> 
<dt><code>is_seq</code>(<var>value</var>)</dt> 
<dd>Return true if <var>value</var> is a sequence. Used internally.</dd> 
<dt><code>join</code>(<var>value</var>)</dt> 
<dd>Replace all newlines in <var>value</var> with <code>\n</code>.</dd> 
<dt><code>justify</code>(<var>value</var>, <var>first_width</var>, <var>latter_width</var>, <var>right_justify</var>, <var>colorize</var>)</dt> 
<dd>Right or left justify the string representing <var>value</var>. The width of the field in the first line is given by <var>first_width</var>. For subsequent lines the width is given by <var>latter_width</var>. If <var>latter_width</var> is -1, <var>first_width</var> is used for all lines. If <var>right_justify</var> is true then the field is right justified within the width of the field. If it is false, then the field is left justified and padded to the full width of the field. If <var>colorize</var> is true, then ledger will honor color settings.</dd> 
<dt><code>market</code>(<var>value</var>, <var>datetime</var>)</dt> 
<dd>Return the price of <var>value</var> at <var>datetime</var>. Note that <var>datetime</var> must be surrounded by brackets in order to be parsed correctly, e.g. [2012/03/23].</dd> 
<dt><code>meta</code>(<var>name</var>)</dt> 
<dd>Return the value of metadata named <var>name</var>.</dd> 
<dt><b>note</b></dt> 
<dd>Return the note for the posting.</dd> 
<dt><b>now</b></dt> 
<dd>Return the current datetime.</dd> 
<dt><b>options</b></dt> 
<dd>A variable that allows access to the values of the given command-line options using the long option names, e.g. to see whether <code>--daily</code> (<code>-D</code>) was given use <b>option.daily</b>.</dd> 
<dt><b>payee</b></dt> 
<dd>Return the payee of the posting.</dd> 
<dt><code>percent</code>(<var>value_a</var>, <var>value_b</var>)</dt> 
<dd>Return the percentage of <var>value_a</var> in relation to <var>value_b</var> (used as 100%).</dd> 
<dt><b>pending</b></dt> 
<dd>Return true if the posting is marked as pending, false otherwise.</dd> 
<dt><code>percent</code>(<var>value_a</var>, <var>value_b</var>)</dt> 
<dd>Return the percentage of <var>value_a</var> in relation to <var>value_b</var>.</dd> 
<dt><code>print</code>(<var>value</var>)</dt> 
<dd>Print <var>value</var> to stdout. Used internally for debugging.</dd> 
<dt><code>quantity</code>(<var>value</var>)</dt> 
<dd>Return the quantity of <var>value</var> for values that have a per-unit cost.</dd> 
<dt><code>quoted</code>(<var>expression</var>)</dt> 
<dd>Surround <var>expression</var> with double quotes.</dd> 
<dt><code>quoted_rfc</code>(<var>expression</var>)</dt> 
<dd>Surround <var>expression</var> with double quotes, compliant with rfc 4180.</dd> 
<dt><b>real</b></dt> 
<dd>Return true if the transaction is real, i.e not an automated or virtual transaction, false otherwise.</dd> 
<dt><code>roundto</code>(<var>value</var>, <var>n</var>)</dt> 
<dd>Return <var>value</var> rounded to <var>n</var> digits. Does not affect formatting.</dd> 
<dt><b>should_bold</b></dt> 
<dd>Return true if expression given to <code>--bold-if</code> evaluates to true. Internal use only!</dd> 
<dt><code>scrub</code>(<var>value</var>)</dt> 
<dd>Clean <var>value</var> using various transformations such as round, stripping value annotations, and more.</dd> 
<dt><code>strip</code>(<var>value</var>)</dt> 
<dd>Strip value annotation from <var>value</var>.</dd> 
<dt><code>tag</code>(<var>name</var>)</dt> 
<dd>Return the value of tag named <var>name</var>.</dd> 
<dt><code>to_amount</code>(<var>value</var>)</dt> 
<dd>Convert <var>value</var> to an amount. Internal use only!</dd> 
<dt><code>to_balance</code>(<var>value</var>)</dt> 
<dd>Convert <var>value</var> to a balance. Internal use only!</dd> 
<dt><code>to_boolean</code>(<var>value</var>)</dt> 
<dd>Convert <var>value</var> to a boolean. Internal use only!</dd> 
<dt><code>to_date</code>(<var>value</var>)</dt> 
<dd>Convert <var>value</var> to a date. Internal use only!</dd> 
<dt><code>to_datetime</code>(<var>value</var>)</dt> 
<dd>Convert <var>value</var> to a datetime. Internal use only!</dd> 
<dt><code>to_int</code>(<var>value</var>)</dt> 
<dd>Return the integer value for <var>value</var>.</dd> 
<dt><code>to_mask</code>(<var>value</var>)</dt> 
<dd>Convert <var>value</var> to a mask. Internal use only!</dd> 
<dt><code>to_sequence</code>(<var>value</var>)</dt> 
<dd>Convert <var>value</var> to a sequence. Internal use only!</dd> 
<dt><code>to_string</code>(<var>value</var>)</dt> 
<dd>Convert <var>value</var> to a character string.</dd> 
<dt><b>today</b></dt> 
<dd>Return today's date.</dd> 
<dt><b>total</b></dt> 
<dd>Return the total of the posting.</dd> 
<dt><b>total_expr</b></dt> 
<dd>Return the calculated total of the posting according to the <code>--total</code> option.</dd> 
<dt><code>trim</code>(<var>value</var>)</dt> 
<dd>Trim leading and trailing whitespace from <var>value</var>.</dd> 
<dt><code>truncated</code>(<var>string</var>, <var>total_len</var>, <var>account_len</var>)</dt> 
<dd>Truncate <var>string</var> to <var>total_len</var> ensuring that each account is at least <var>account_len</var> long.</dd> 
<dt><b>virtual</b></dt> 
<dd>Return true if the transaction is virtual, e.g automated, false otherwise.</dd> 
<dt><code>averaged_lots</code>()</dt> 
<dd>Return lots with averaged prices.</dd> 
<dt><code>clear_commodity</code>()</dt> 
<dd>Clear commodity pricing information.</dd> 
<dt><code>commodity_price</code>(<var>commodity</var>)</dt> 
<dd>Return the price of the given commodity.</dd> 
<dt><code>display_amount</code>(<var>amount</var>)</dt> 
<dd>Format amount for display.</dd> 
<dt><code>display_total</code>(<var>total</var>)</dt> 
<dd>Format total for display.</dd> 
<dt><code>lot_date</code>(<var>posting</var>)</dt> 
<dd>Return the lot date of a posting.</dd> 
<dt><code>lot_price</code>(<var>posting</var>)</dt> 
<dd>Return the lot price of a posting.</dd> 
<dt><code>lot_tag</code>(<var>posting</var>)</dt> 
<dd>Return the lot tag of a posting.</dd> 
<dt><code>nail_down</code>(<var>amount</var>)</dt> 
<dd>Fix the precision of an amount.</dd> 
<dt><code>round</code>(<var>amount</var>)</dt> 
<dd>Round an amount to standard precision.</dd> 
<dt><code>rounded</code>(<var>amount</var>)</dt> 
<dd>Return rounded version of amount.</dd> 
<dt><code>set_commodity_price</code>(<var>commodity</var>, <var>price</var>)</dt> 
<dd>Set the price for a commodity.</dd> 
<dt><code>top_amount</code>(<var>amount</var>)</dt> 
<dd>Return the top-level amount.</dd> 
<dt><code>unround</code>(<var>amount</var>)</dt> 
<dd>Remove rounding from an amount.</dd> 
<dt><code>unrounded</code>(<var>amount</var>)</dt> 
<dd>Return unrounded version of amount.</dd>
</dl> <h2>DEBUG COMMANDS</h2>
<p>In addition to the regular reporting commands, <code>ledger</code> also accepts several debug commands:</p>
<dl> 
<dt><code>args</code> [<var>report-query</var>]</dt> 
<dd>Display complete analysis of how <code>ledger</code> interpreted the given <var>report-query</var>. Useful if you want to understand how report queries are translated into value expressions.</dd> 
<dt><code>eval</code> [<var>value-expression</var>]</dt> 
<dd>Evaluate the given <var>value-expression</var> and prints the result. For more on value expressions, see the section EXPRESSIONS.</dd> 
<dt><code>format</code> [<var>format-string</var>]</dt> 
<dd>Display an analysis of how <var>format-string</var> was parsed, and what it would look like applied to a sample transaction. For more on format strings, see the section FORMATS.</dd> 
<dt><code>generate</code></dt> 
<dd>Generate 50 randomly composed yet valid <code>ledger</code> transactions.</dd> 
<dt><code>parse</code> [<var>value-expression</var>]</dt> 
<dd>Parse the given <var>value-expression</var> and display an analysis of the expression tree and its evaluated value. For more on value expressions, see the section EXPRESSIONS.</dd> 
<dt><code>python</code> [<var>file</var>]</dt> 
<dd>Invoke a Python interpreter to read the given <var>file</var>. What is special about this is that the <code>ledger</code> module is builtin, not read from disk, so it doesn't require <code>ledger</code> to be installed anywhere, or the shared library variants to be built.</dd> 
<dt><code>reload</code></dt> 
<dd>Reload all data files for the current session immediately. Can only be used in the REPL.</dd> 
<dt><code>template</code> [<var>draft-template</var>]</dt> 
<dd>Display information about how <var>draft-template</var> was parsed. See the section on DRAFTS.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Every option to <code>ledger</code> may be set using an environment variable if the option has a long name. For example setting the environment variable <code>LEDGER_DATE_FORMAT=&quot;%d.%m.%Y&quot;</code> will have the same effect as specifying <code>--date-format</code> <var>'%d.%m.%Y'</var> on the command-line. Options on the command-line always take precedence over environment variable settings, however.</p> <h2>FILES</h2>
<dl> 
<dt>$XDG_CONFIG_HOME/ledger/ledgerrc</dt> <dd style="width: auto;"> </dd> 
<dt>~/.config/ledger/ledgerrc</dt> <dd style="width: auto;"> </dd> 
<dt>~/.ledgerrc</dt> 
<dd>Your personal <code>ledger</code> initializations.</dd>
</dl> <h2>SEE ALSO</h2>
<p>beancount(1), hledger(1)</p>
<p>The full documentation for <code>ledger</code> is maintained as a Texinfo manual. If the <code>info</code> program is installed on your system, the command</p>
<p><code>info ledger3</code></p><p>should give you access to the complete manual.</p><h2>AUTHORS</h2>
<p>John Wiegley ⟨johnw@newartisans.com⟩</p>
