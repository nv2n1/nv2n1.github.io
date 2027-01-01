---
title: "units_cur(1)"
name: "units_cur"
section: "1"
letter: "u"
url: "/docs/linux/man/1-units_cur/"
description: "units_cur – update currency information for units(1)"
---

<p>units_cur – update currency information for <b><a href="/docs/linux/man/1-units/">units</a></b>(1)</p>
 <h2>SYNOPSIS</h2>
<pre><code>units_cur [options] [&lt;currency_file&gt; [&lt;crypto_file&gt; [&lt;metals_file&gt; [&lt;cpi_file&gt;]]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>units_cur</b> updates the currency information, crypto prices, precious metal prices, and consumer price index data for units.</p>
 <h2>OPTIONS</h2>
<p>If a <i>file</i> is specified as argument, the updated information will be written there instead of in the default file (see below). Specifying <b>-</b> causes the updated information to be written to standard output. Specifying <b>.</b> causes the file to be skipped.</p>

<dl> 
<dt><b>-h</b></dt> 
<dd>shows help information and exits.</dd> 
<dt><b>-c</b>, <b>--crypto</b> <b>coingecko</b>|<b>packetizer</b></dt> 
<dd>sets the crypto data source (default: coingecko).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>displays the <b>units_cur</b> version.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>displays details when fetching currency data.</dd> 
<dt><b>-s</b>, <b>--source</b> <b>exchangerate_api</b>|<b>floatrates</b>|<b>eubank</b>|<b>fixer</b>|<b>openexchangerates</b></dt> 
<dd>sets the currency data source (default: exchangerate_api).</dd> 
<dt><b>-b</b>, <b>--base</b> <b><i>base</i></b></dt> 
<dd>sets the base currency (when allowed by the data source). <i>base</i> should be a three-letter ISO currency code such as USD. The specified currency will be the primitive currency unit used by <b>units</b>. Only the floatrates source supports this option.</dd> 
<dt><b>-k</b>, <b>--key</b> <b><i>key</i></b></dt> 
<dd>sets the API key for sources that require it.</dd> 
<dt><b>--blskey</b> <b><i>bls_key</i></b></dt> 
<dd>sets the BLS key for fetching CPI data.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/var/lib/units/currency.units</dt> 
<dd>Default currency information.</dd> 
<dt>/var/lib/units/crypto.units</dt> 
<dd>Default crypto prices.</dd> 
<dt>/var/lib/units/metal_prices.units</dt> 
<dd>Default precious metal prices.</dd> 
<dt>/var/lib/units/cpi.units</dt> 
<dd>Default consumer price index data.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-units/">units</a></b>(1)</p>
 <h2>AUTHORS</h2>
<p><b>units</b> was written by Adrian Mariano &lt;adrianm@gnu.org&gt;.</p>
<p>This manual page was written by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>units_cur</b> version 5.1 (<b>units</b> version 2.26).</p>
