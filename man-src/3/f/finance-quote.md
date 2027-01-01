---
title: "Finance::Quote(3)"
name: "finance-quote"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote/"
description: "Finance::Quote – Get stock and mutual fund quotes from various exchanges"
---

<p>Finance::Quote – Get stock and mutual fund quotes from various exchanges</p> <h2>SYNOPSIS</h2>
<pre><code>   use Finance::Quote;
   $q = Finance::Quote-&gt;new;
   %quotes  = $q-&gt;fetch("nasdaq", @stocks);</code></pre><h2>DESCRIPTION</h2>
<p>This module gets stock quotes from various internet sources all over the world. Quotes are obtained by constructing a quoter object and using the fetch method to gather data, which is returned as a two-dimensional hash (or a reference to such a hash, if called in a scalar context). For example:</p>

<pre>    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch(&quot;australia&quot;, &quot;CML&quot;);
    print &quot;The price of CML is &quot;.$info{&quot;CML&quot;, &quot;price&quot;};
</pre>
<p>The first part of the hash (eg, &quot;CML&quot;) is referred to as the stock. The second part (in this case, &quot;price&quot;) is referred to as the label.</p> <h3>LABELS</h3>
<p>When information about a stock is returned, the following standard labels may be used. Some custom-written modules may use labels not mentioned here. If you wish to be certain that you obtain a certain set of labels for a given stock, you can specify that using <b>require_labels()</b>.</p>

<pre>    ask          Ask
    avg_vol      Average Daily Vol
    bid          Bid
    cap          Market Capitalization
    close        Previous Close
    currency     Currency code for the returned data
    date         Last Trade Date  (MM/DD/YY format)
    day_range    Day's Range
    div          Dividend per Share
    div_date     Dividend Pay Date
    div_yield    Dividend Yield
    eps          Earnings per Share
    errormsg     If success is false, this field may contain the reason why.
    ex_div       Ex-Dividend Date.
    exchange     The exchange the information was obtained from.
    high         Highest trade today
    isin         International Securities Identification Number
    isodate      ISO 8601 formatted date 
    last         Last Price
    low          Lowest trade today
    method       The module (as could be passed to fetch) which found this information.
    name         Company or Mutual Fund Name
    nav          Net Asset Value
    net          Net Change
    open         Today's Open
    p_change     Percent Change from previous day's close
    pe           P/E Ratio
    success      Did the stock successfully return information? (true/false)
    time         Last Trade Time
    type         The type of equity returned
    volume       Volume
    year_range   52-Week Range
    yield        Yield (usually 30 day avg)
</pre>
<p>If all stock lookups fail (possibly because of a failed connection) then the empty list may be returned, or undef in a scalar context.</p> <h2>INSTALLATION</h2>
<p>Please note that the Github repository is not meant for general users of Finance::Quote for installation.</p>
<p>If you downloaded the Finance-Quote-N.NN.tar.gz tarball from CPAN (N.NN is the version number, ex: Finance-Quote-1.50.tar.gz), run the following commands:</p>

<pre>    tar xzf Finance-Quote-1.50.tar.gz
    cd Finance-Quote-1.50.tar.gz
    perl Makefile.PL
    make
    make test
    make install
</pre>
<p>If you have the CPAN module installed: Using cpanm (Requires App::cpanminus)</p>

<pre>    cpanm Finance::Quote
</pre>
<p>or Using CPAN shell</p>

<pre>    perl -MCPAN -e shell
    install Finance::Quote
</pre> <h2>SUPPORT AND DOCUMENTATION</h2>
<p>After installing, you can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Finance::Quote
</pre>
<p>You can also look for information at:</p>
<dl> 
<dt>Finance::Quote GitHub project</dt> 
<dd>https://github.com/finance-quote/finance-quote</dd> 
<dt>Search CPAN</dt> 
<dd>http://search.cpan.org/dist/Finance-Quote</dd> 
<dt>The Finance::Quote home page</dt> 
<dd>http://finance-quote.sourceforge.net/</dd> 
<dt>The Finance::YahooQuote home page</dt> 
<dd>http://www.padz.net/~djpadz/YahooQuote/</dd> 
<dt>The GnuCash home page</dt> 
<dd>http://www.gnucash.org/</dd>
</dl> <h2>PUBLIC CLASS METHODS</h2>
<p>Finance::Quote implements public class methods for constructing a quoter object, getting or setting default class values, and for listing available methods.</p> <h3>new</h3>
<pre>    my $q = Finance::Quote-&gt;new()
    my $q = Finance::Quote-&gt;new('-defaults')
    my $q = Finance::Quote-&gt;new(timeout =&gt; 30)
    my $q = Finance::Quote-&gt;new('YahooJSON', fetch_currency =&gt; 'EUR')
    my $q = Finance::Quote-&gt;new('alphavantage' =&gt; {API_KEY =&gt; '...'})
    my $q = Finance::Quote-&gt;new(currency_rates =&gt; {order =&gt; ['ECB', 'Fixer'], 'fixer' =&gt; {API_KEY =&gt; '...'}});
</pre>
<p>Finance::Quote modules access a wide range of sources to provide quotes. A module provides one or more methods to fetch quotes. One method is usually the name of the module in lower case. Other methods, if provided, are descriptive names, such as 'canada', 'nasdaq', or 'nyse'.</p>
<p>A Finance::Quote object uses one or more methods to fetch quotes for securities.</p>
<p>&quot;new&quot; constructs a Finance::Quote object and enables the caller to load only specific modules, set parameters that control the behavior of the fetch method, and pass method specific parameters.</p>
<dl> 
<dt>&quot;timeout =&gt; T&quot; sets the web request timeout to &quot;T&quot; seconds</dt> 
 
<dt>&quot;failover =&gt; B&quot; where &quot;B&quot; is a boolean value indicating if failover in fetch is permitted</dt> 
 
<dt>&quot;fetch_currency =&gt; C&quot; sets the desired currency code to &quot;C&quot; for fetch results</dt> 
 
<dt>&quot;currency_rates =&gt; H&quot; configures the order currency rate modules are consulted for exchange rates and currency rate module options</dt> 
 
<dt>&quot;required_labels =&gt; A&quot; sets the required labels for fetch results to array &quot;A&quot;</dt> 
 
<dt>&quot;ModuleName&quot; as a string is the name of a specific Finance::Quote::Module to load</dt> 
 
<dt>&quot;methodname =&gt; H&quot; passes hash &quot;H&quot; to methodname during fetch to configure the method</dt> 

</dl>
<p>With no arguments, &quot;new&quot; creates a Finance::Quote object with the default methods. If the environment variable FQ_LOAD_QUOTELET is set, then the contents of FQ_LOAD_QUOTELET (split on whitespace) will be used as the argument list. This allows users to load their own custom modules without having to change existing code. If any method names are passed to &quot;new&quot; or the flag '-defaults' is included in the argument list, then FQ_LOAD_QUOTELET is ignored.</p>
<p>When <b>new()</b> is passed one or more class name arguments, an object is created with only the specified modules loaded. If the first argument is '-defaults', then the default modules will be loaded first, followed by any other specified modules. Note that the FQ_LOAD_QUOTELET environment variable must begin with '-defaults' if you wish the default modules to be loaded.</p>
<p>Method names correspond to the Perl module in the Finance::Quote module space. For example, &quot;Finance::Quote-&gt;new('ASX')&quot; will load the module Finance::Quote::ASX, which provides the method &quot;asx&quot;.</p>
<p>Some methods require API keys or have unique options. Passing 'method =&gt; HASH' to <b>new()</b> enables the caller to provide a configuration HASH to the corresponding method.</p>
<p>The key 'currency_rates' configures the Finanace::Quote currency rate conversion. By default, to maintain backward compatibility, Finance::Quote::CurrencyRates::AlphaVantage is used for currency conversion. This end point requires an API key, which can either be set in the environment or included in the configuration hash. To specify a different primary currency conversion method or configure fallback methods, include the 'order' key, which points to an array of Finance::Quote::CurrencyRates module names. Setting the environment variable FQ_CURRENCY will change the default endpoint used for currency conversion. See the documentation for the individual Finance::Quote::CurrencyRates modules to learn more.</p> <h3>get_default_currency_fields</h3>
<pre>    my @fields = Finance::Quote::get_default_currency_fields();
</pre>
<p>&quot;get_default_currency_fields&quot; returns the standard list of fields in a quote that are automatically converted during currency conversion. Individual modules may override this list.</p> <h3>get_default_timeout</h3>
<pre>    my $value = Finance::Quote::get_default_timeout();
</pre>
<p>&quot;get_default_timeout&quot; returns the current Finance::Quote default timeout in seconds for web requests. Finance::Quote does not specify a default timeout, deferring to the underlying user agent for web requests. So this function will return undef unless &quot;set_default_timeout&quot; was previously called.</p> <h3>set_default_timeout</h3>
<pre>    Finance::Quote::set_default_timeout(45);
</pre>
<p>&quot;set_default_timeout&quot; sets the Finance::Quote default timeout to a new value.</p> <h3>get_methods</h3>
<pre>    my @methods = Finance::Quote::get_methods();
</pre>
<p>&quot;get_methods&quot; returns the list of methods that can be passed to &quot;new&quot; when creating a quoter object and as the first argument to &quot;fetch&quot;.</p> <h3>get_features</h3>
<pre>    my %features = Finance::Quote::get_features();
</pre>
<p>&quot;get_features&quot; returns a hash with three keys: quote_methods, quote_modules, and currency_modules.</p>

<pre>    $features{quote_methods} is a hash with key/value pairs of method_name =&gt; [array of module names]
    $features{quote_modules} is a hash with key/value pairs of module_name =&gt; [array of parameter names]
    $features{currency_modules} is a hash with key/value pairs of currency_module_name =&gt; [array of paramater names]
</pre>
<p>Parameter names are values that the module needs to function, such as API_KEY. Most modules will have an empty list. Modules with a parameter are configured when creating the Finance::Quote by passing the argument</p>

<pre>   'module_name_in_lower_case' =&gt; {paramter =&gt; value}
</pre>
<p>to Finance::Quote-&gt;<b>new()</b>.</p>
<p>The keys of the $features{currency_modules} hash are the names of currency modules that can be used for currency conversion and the order in which the modules are used is controlled by the argument</p>

<pre>    currency_rates =&gt; {order =&gt; [subset of $features{currency_modules}]}
</pre>
<p>to Finance::Quote-&gt;<b>new()</b>. By default, AlphaVantage in used for currency conversion, &quot;order&quot; can be set to use other currency modules. The currency module used can also be changed by setting the FQ_CURRENCY environment variable. Please note that some of the alternate currency modules require API keys.</p> <h2>PUBLIC OBJECT METHODS</h2> <h3>B_to_billions</h3>
<pre>    my $value = $q-&gt;B_to_billions(&quot;20B&quot;);
</pre>
<p>&quot;B_to_billions&quot; is a utility function that expands a numeric string with a &quot;B&quot; suffix to the corresponding multiple of 1000000000.</p> <h3>decimal_shiftup</h3>
<pre>    my $value = $q-&gt;decimal_shiftup(&quot;123.45&quot;, 1);  # returns 1234.5
    my $value = $q-&gt;decimal_shiftup(&quot;0.25&quot;, 1);    # returns 2.5
</pre>
<p>&quot;decimal_shiftup&quot; moves a the decimal point in a numeric string the specified number of places to the right.</p> <h3>fetch</h3>
<pre>    my %stocks  = $q-&gt;fetch(&quot;alphavantage&quot;, &quot;IBM&quot;, &quot;MSFT&quot;, &quot;LNUX&quot;);
    my $hashref = $q-&gt;fetch(&quot;nasdaq&quot;, &quot;IBM&quot;, &quot;MSFT&quot;, &quot;LNUX&quot;);
</pre>
<p>&quot;fetch&quot; takes a method as its first argument and the remaining arguments are treated as securities. If the quoter $q was constructed with a specific method or methods, then only those methods are available.</p>
<p>When called in an array context, a hash is returned. In a scalar context, a reference to a hash will be returned. The keys for the returned hash are &quot;{SECURITY,LABEL}&quot;. For the above example call, $stocks{&quot;IBM&quot;,&quot;high&quot;} is the high value for IBM.</p>
<p>$q-&gt;<b>get_methods()</b> returns the list of valid methods for quoter object $q. Some methods specify a specific Finance::Quote module, such as 'alphavantage'. Other methods are available from multiple Finance::Quote modules, such as 'nasdaq'. The quoter failover over option determines if multiple modules are consulted for methods such as 'nasdaq' that more than one implementation.</p> <h3>get_failover</h3>
<pre>    my $failover = $q-&gt;get_failover();
</pre>
<p>Failover is when the &quot;fetch&quot; method attempts to retrieve quote information for a security from alternate sources when the requested method fails. &quot;get_failover&quot; returns a boolean value indicating if the quoter object will use failover or not.</p> <h3>set_failover</h3>
<pre>    $q-&gt;set_failover(False);
</pre>
<p>&quot;set_failover&quot; sets the failover flag on the quoter object.</p> <h3>get_fetch_currency</h3>
<pre>    my $currency = $q-&gt;get_fetch_currency();
</pre>
<p>&quot;get_fetch_currency&quot; returns either the desired currency code for the quoter object or undef if no target currency was set during construction or with the &quot;set_fetch_currency&quot; function.</p> <h3>set_fetch_currency</h3>
<pre>    $q-&gt;set_fetch_currency(&quot;FRF&quot;);  # Get results in French Francs.
</pre>
<p>&quot;set_fetch_currency&quot; method is used to request that all information be returned in the specified currency. Note that this increases the chance stock-lookup failure, as remote requests must be made to fetch both the stock information and the currency rates. In order to improve reliability and speed performance, currency conversion rates are cached and are assumed not to change for the duration of the Finance::Quote object.</p>
<p>See the introduction to this page for information on how to configure the source of currency conversion rates.</p> <h3>get_required_labels</h3>
<pre>    my @labels = $q-&gt;get_required_labels();
</pre>
<p>&quot;get_required_labels&quot; returns the list of labels that must be populated for a security quote to be considered valid and returned by &quot;fetch&quot;.</p> <h3>set_required_labels</h3>
<pre>    my $labels = ['close', 'isodate', 'last'];
    $q-&gt;set_required_labels($labels);
</pre>
<p>&quot;set_required_labels&quot; updates the list of required labels for the quoter object.</p> <h3>get_timeout</h3>
<pre>    my $timeout = $q-&gt;get_timeout();
</pre>
<p>&quot;get_timeout&quot; returns the timeout in seconds the quoter object is using for web requests.</p> <h3>set_timeout</h3>
<pre>    $q-&gt;set_timeout(45);
</pre>
<p>&quot;set_timeout&quot; updated the timeout in seconds for the quoter object.</p> <h3>store_date</h3>
<pre>    $quoter-&gt;store_date(\%info, $stocks, {eurodate =&gt; '06/11/2020'});
</pre>
<p>&quot;store_date&quot; is used by modules to consistent store date information about securities. Given the various pieces of a date, this function figures out how to construct a ISO date (yyyy-mm-dd) and US date (mm/dd/yyyy) and stores those values in %info for security $stock.</p> <h3>get_user_agent</h3>
<pre>    my $ua = $q-&gt;get_user_agent();
</pre>
<p>&quot;get_user_agent&quot; returns the LWP::UserAgent the quoter object is using for web requests.</p> <h3>isoTime</h3>
<pre>    $q-&gt;isoTime(&quot;11:39PM&quot;);    # returns &quot;23:39&quot;
    $q-&gt;isoTime(&quot;9:10 AM&quot;);    # returns &quot;09:10&quot;
</pre>
<p>&quot;isoTime&quot; returns an ISO formatted time.</p> <h2>PUBLIC CLASS OR OBJECT METHODS</h2>
<p>The following methods are available as class methods, but can also be called from Finance::Quote objects.</p> <h3>scale_field</h3>
<pre>    my $value = Finance::Quote-&gt;scale_field('1023', '0.01')
</pre>
<p>&quot;scale_field&quot; is a utility function that scales the first argument by the second argument. In the above example, &quot;value&quot; is '10.23'.</p> <h3>currency</h3>
<pre>    my $value = $q-&gt;currency('15.95 USD', 'AUD');
    my $value = Finance::Quote-&gt;currency('23.45 EUR', 'RUB');
</pre>
<p>&quot;currency&quot; converts a value with a currency code suffix to another currency using the current exchange rate as determined by the Finance::Quote::CurrencyRates method or methods configured for the quoter $q. When called as a class method, Finance::Quote::AlphaVantage is the default, which requires an API key. See the introduction for information on configuring currency rate conversions and see Finance::Quote::CurrencyRates::AlphaVantage for information about the API key.</p> <h3>currency_lookup</h3>
<pre>    my $currency = $quoter-&gt;currency_lookup();
    my $currency = $quoter-&gt;currency_lookup( name =&gt; &quot;Caribbean&quot;);
    my $currency = $quoter-&gt;currency_loopup( country =&gt; qw/denmark/i );
    my $currency = $q-&gt;currency_lookup(country =&gt; qr/united states/i, number =&gt; 840);
</pre>
<p>&quot;currency_lookup&quot; takes zero or more constraints and filters the list of currencies known to Finance::Quote. It returns a hash reference where the keys are ISO currency codes and the values are hash references containing metadata about the currency.</p>
<p>A constraint is a key name and either a scalar or regular expression. A currency satisfies the constraint if its metadata hash contains the constraint key and the value of that metadata field matches the regular expression or contains the constraint value as a substring. If the metadata field is an array, then it satisfies the constraint if any value in the array satisfies the constraint.</p> <h3>parse_csv</h3>
<pre>    my @list = Finance::Quote::parse_csv($string);
</pre>
<p>&quot;parse_csv&quot; is a utility function for splitting a comma separated value string into a list of terms, treating double-quoted strings that contain commas as a single value.</p> <h3>parse_csv_semicolon</h3>
<pre>    my @list = Finance::Quote::parse_csv_semicolon($string);
</pre>
<p>&quot;parse_csv&quot; is a utility function for splitting a semicolon separated value string into a list of terms, treating double-quoted strings that contain semicolons as a single value.</p> <h2>LEGACY METHODS</h2> <h3>default_currency_fields</h3>
<p>Replaced with <b>get_default_currency_fields()</b>.</p> <h3>sources</h3>
<p>Replaced with <b>get_methods()</b>.</p> <h3>failover</h3>
<p>Replaced with <b>get_failover()</b> and <b>set_failover()</b>.</p> <h3>require_labels</h3>
<p>Replaced with <b>get_required_labels()</b> and <b>set_required_labels()</b>.</p> <h3>user_agent</h3>
<p>Replaced with <b>get_user_agent()</b>.</p> <h3>set_currency</h3>
<p>Replaced with <b>get_fetch_currency()</b> and <b>set_fetch_currency()</b>.</p> <h2>ENVIRONMENT</h2>
<p>Finance::Quote respects all environment that your installed version of LWP::UserAgent respects. Most importantly, it respects the http_proxy environment variable.</p> <h2>USAGE COUNTER</h2>
<p>A simple usage counter has been enabled. Other than the user's IP address, Finance::Quote version, and which method was used, no other data is collected. To opt out of your usage being counted, set the environment variable &quot;FQ_NOCOUNT&quot;.</p> <h2>BUGS</h2>
<p>The caller cannot control the fetch failover order.</p>
<p>The two-dimensional hash is a somewhat unwieldly method of passing around information when compared to references</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<pre> Copyright 1998, Dj Padzensky
 Copyright 1998, 1999 Linas Vepstas
 Copyright 2000, Yannick LE NY (update for Yahoo Europe and YahooQuote)
 Copyright 2000-2001, Paul Fenwick (updates for ASX, maintenance and release)
 Copyright 2000-2001, Brent Neal (update for TIAA-CREF)
 Copyright 2000 Volker Stuerzl (DWS)
 Copyright 2001 Rob Sessink (AEX support)
 Copyright 2001 Leigh Wedding (ASX updates)
 Copyright 2001 James Treacy (TD Waterhouse support)
 Copyright 2008 Erik Colson (isoTime)
</pre>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Currency information fetched through this module is bound by the terms and conditons of the data source.</p>
<p>Other copyrights and conditions may apply to data fetched through this module. Please refer to the sub-modules for further information.</p> <h2>AUTHORS</h2>
<p>The following list are those contributors with 5 or more commits in the GitHub repository. Please see the Git log for all the authors who have helped with Finance::Quote.</p>

<pre>  Erik Colson &lt;eco@ecocode.net&gt;
  Bruce Schuck &lt;bschuck@asgard-systems.com&gt;
  Paul Fenwick &lt;pjf@perltraining.com.au&gt;
  Vincent Lucarelli &lt;vincent.lucarelli@gmail.com&gt;
  David Hampton &lt;hampton-sf@rainbolthampton.net&gt;
  jvolkening &lt;jdv@base2bio.com&gt;
  Pawel Konieczny &lt;konieczp@zonnet.nl&gt;
  Mike Alexander &lt;mta@umich.edu&gt;
  AndreJ &lt;Andre-J@users.noreply.github.com&gt;
  Vinay S Shastry &lt;vinayshastry@gmail.com&gt;
  Bradley Dean &lt;bjdean@bjdean.id.au&gt;
  Brent Neal &lt;brent@reindeergraphics.com&gt;
  Jacinta Richardson &lt;jarich@perltraining.com.au&gt;
  e-dorigatti &lt;emilio.dorigatti@gmail.com&gt;
  goodvibes2 &lt;goodchris96@gmail.com&gt;
  Paul Howarth &lt;paul@city-fan.org&gt;
  Sam Morris &lt;sam@robots.org.uk&gt;
  Linas Vepstas &lt;linas@linas.org&gt;
  Rajan Vaswani &lt;111571283+bgr22112@users.noreply.github.com&gt;
  Hiranya Samarasekera &lt;hiranyas@gmail.com&gt;
  Manuel Friedli &lt;manuel@fritteli.ch&gt;
</pre>
<p>The Finance::Quote home page can be found at http://finance-quote.sourceforge.net/</p>
<p>The Finance::YahooQuote home page can be found at http://www.padz.net/~djpadz/YahooQuote/</p>
<p>The GnuCash home page can be found at http://www.gnucash.org/</p> <h2>SEE ALSO</h2>
<pre>  Finance::Quote::CurrencyRates::AlphaVantage,
  Finance::Quote::CurrencyRates::CurrencyFreaks,
  Finance::Quote::CurrencyRates::ECB,
  Finance::Quote::CurrencyRates::FinanceAPI,
  Finance::Quote::CurrencyRates::Fixer,
  Finance::Quote::CurrencyRates::Frankfurter,
  Finance::Quote::CurrencyRates::OpenExchange,
  Finance::Quote::CurrencyRates::TwelveData,
  Finance::Quote::CurrencyRates::UniRate,
  Finance::Quote::CurrencyRates::YahooJSON,
  Finance::Quote::ASEGR,
  Finance::Quote::ASX,
  Finance::Quote::BorsaItaliana,
  Finance::Quote::BSEIndia,
  Finance::Quote::Bourso,
  Finance::Quote::BVB,
  Finance::Quote::CSE,
  Finance::Quote::Comdirect,
  Finance::Quote::Consorsbank,
  Finance::Quote::Currencies,
  Finance::Quote::Deka,
  Finance::Quote::FinanceAPI,
  Finance::Quote::Finanzpartner,
  Finance::Quote::Finnhub,
  Finance::Quote::Fondsweb,
  Finance::Quote::Fool,
  Finance::Quote::FTfunds,
  Finance::Quote::GoldMoney,
  Finance::Quote::GoogleWeb,
  Finance::Quote::IndiaMutual,
  Finance::Quote::MarketWatch,
  Finance::Quote::MorningstarCH,
  Finance::Quote::MorningstarJP,
  Finance::Quote::MorningstarUK,
  Finance::Quote::NSEIndia,
  Finance::Quote::NZX,
  Finance::Quote::OnVista,
  Finance::Quote::SIX,
  Finance::Quote::StockData,
  Finance::Quote::Stooq,
  Finance::Quote::SwissFundData,
  Finance::Quote::TSP,
  Finance::Quote::TMX,
  Finance::Quote::TesouroDireto,
  Finance::Quote::TreasuryDirect,
  Finance::Quote::TwelveData,
  Finance::Quote::Union,
  Finance::Quote::USBonds,
  Finance::Quote::YahooJSON,
  Finance::Quote::YahooWeb,
  Finance::Quote::XETRA,
  Finance::Quote::ZA
</pre>
<p>You should have received the Finance::Quote hacker's guide with this package. Please read it if you are interested in adding extra methods to this package. The latest hacker's guide can also be found on GitHub at https://github.com/finance-quote/finance-quote/blob/master/Documentation/Hackers-Guide</p> <h2>DONATIONS</h2>
<p>While the contributors to Finance::Quote are happy to volunteer their time and resources on this project, donations are helpful and great way to say thank you. So far the only real cost to the team is domain registration for finance-quote.org. However, some operating systems and hardware upgrades do have a cost. Access to the latest or current environments is needed for development and testing. Upgrades to the latest MS Windows often includes a cost, and recently Apple's move to ARM/M1/M2 CPUs has stifled some contributors' ability to assist. With that in mind, you can send donations to the email address donations@finance-quote.org through PayPal. If it's for a particular contributor, please indicate in a note while submitting the donation through PayPal.</p>
<p>Additionally, Bitcoin donations can be received at 37Bg4EMAp575j4iL9jHv1ZhDgiropU38jY.</p>
