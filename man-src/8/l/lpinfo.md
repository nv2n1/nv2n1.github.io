---
title: "lpinfo(8)"
name: "lpinfo"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lpinfo/"
description: "lpinfo – show available devices or drivers (deprecated)"
---

<p>lpinfo – show available devices or drivers (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>lpinfo [ -h server[:port] ] [
    -E ] [ -l ] [ --device-id device-id-string ] [
    --exclude-schemes scheme-list ] [ --include-schemes
    scheme-list ] [ --language locale ] [
    --make-and-model name ] [ --product name ]
    -m
  
  lpinfo [ -h server[:port] ] [ -E ] [
    -l ] [ --exclude-schemes scheme-list ] [
    --include-schemes scheme-list ] [ --timeout
    seconds ] -v</code></pre><h2>DESCRIPTION</h2>
<p><b>lpinfo</b> lists the available devices or drivers known to the CUPS server. The first form (<i>-m</i>) lists the available drivers, while the second form (<i>-v</i>) lists the available devices.</p> <h2>OPTIONS</h2>
<p><b>lpinfo</b> accepts the following options:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>Forces encryption when connecting to the server.</dd> 
<dt><b>-h </b><i>server</i>[<b>:</b><i>port</i>]</dt> 
<dd>Selects an alternate server. Note: This option must occur before all others.</dd> 
<dt><b>-l</b></dt> 
<dd>Shows a &quot;long&quot; listing of devices or drivers.</dd> 
<dt><b>--device-id </b><i>device-id-string</i></dt> 
<dd>Specifies the IEEE-1284 device ID to match when listing drivers with the <i>-m</i> option.</dd> 
<dt><b>--exclude-schemes </b><i>scheme-list</i></dt> 
<dd>Specifies a comma-delimited list of device or PPD schemes that should be excluded from the results. Static PPD files use the &quot;file&quot; scheme.</dd> 
<dt><b>--include-schemes </b><i>scheme-list</i></dt> 
<dd>Specifies a comma-delimited list of device or PPD schemes that should be included in the results. Static PPD files use the &quot;file&quot; scheme.</dd> 
<dt><b>--language </b><i>locale</i></dt> 
<dd>Specifies the language to match when listing drivers with the <i>-m</i> option.</dd> 
<dt><b>--make-and-model </b><i>name</i></dt> 
<dd>Specifies the make and model to match when listing drivers with the <i>-m</i> option.</dd> 
<dt><b>--product </b><i>name</i></dt> 
<dd>Specifies the product to match when listing drivers with the <i>-m</i> option.</dd> 
<dt><b>--timeout </b><i>seconds</i></dt> 
<dd>Specifies the timeout when listing devices with the <i>-v</i> option.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>The <i>lpinfo</i> command is unique to CUPS.</p> <h2>EXAMPLES</h2>
<p>List all devices:</p>
<pre>    lpinfo -v
</pre>
<p>List all drivers:</p>
<pre>    lpinfo -m
</pre>
<p>List drivers matching &quot;HP LaserJet&quot;:</p>
<pre>    lpinfo --make-and-model &quot;HP LaserJet&quot; -m</pre> <h2>NOTES</h2>
<p>CUPS printer drivers and backends are deprecated and will no longer be supported in a future feature release of CUPS. Printers that do not support IPP can be supported using applications such as <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lpadmin/">lpadmin</a></b>(8), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
