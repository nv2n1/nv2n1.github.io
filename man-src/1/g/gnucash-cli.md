---
title: "gnucash-cli(1)"
name: "gnucash-cli"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnucash-cli/"
description: "gnucash-cli – command line tool to go with GnuCash"
---

<p>gnucash-cli – command line tool to go with GnuCash</p> <h2>SYNOPSIS</h2>
<pre><code>gnucash-cli [options] [ accounts.gnucash ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnucash-cli</b> enables certain intraction with a gnucash datafile directly from the command line.</p>
<p>It has two modes: <b>quotes</b> mode and <b>report</b> mode.</p>
 <h2>Quotes Mode (activated with --quotes &lt;cmd&gt;)</h2>
<p>This mode has options to get online quotes for foreign currencies and stocks in the given data file. It supports the following command:</p>
<dl> 
<dt>info</dt> 
<dd>Shows Finance::Quote version and exposed quote sources.</dd> 
<dt>get</dt> 
<dd>Retrieves online quotes. Note this requires Finance::Quote to be properly configured for your system. <p>The <b>get</b> command takes the following options:</p> </dd> 
<dt>--namespace=REGEXP</dt> 
<dd>Regular expression determining which namespace commodities will be retrieved.  </dd> 
<dt>dump</dt> 
<dd>Fetches current quotes for specified currencies or stocks from a specified namespace and print the results to the console. This must be followed with a source and one or more symbols, unless the source is &quot;currency&quot; in which case it must be followed with two or more symbols, the first of which is the currency in which exchange rates for the rest will be quoted. <p>The <b>dump</b> command takes the option</p> </dd> 
<dt>-v</dt> 
 
<dt>--verbose</dt> 
<dd>Lists all of the parameters Finance::Quote returns for the symbol instead of only the ones that Gnucash requires.  </dd>
</dl> <h2>Report Mode (activated with --report &lt;cmd&gt;)</h2>
<p>This mode has options to work with reports in the given data file. It supports the following command:</p>
<dl> 
<dt>run</dt> 
<dd>Runs a report on the given data file. <p>The <b>run</b> command takes the following options:</p> </dd> 
<dt>--name=REPORT_NAME</dt> 
<dd>Name of the report to run</dd> 
<dt>--export-type=TYPE</dt> 
<dd>Specify export type</dd>
</dl> <h2>General Options</h2>
<dl> 
<dt>--version</dt> 
<dd>Show <b>GnuCash</b> version</dd> 
<dt>--help</dt> 
<dd>Show this help message</dd> 
<dt>--debug</dt> 
<dd>Enable debugging mode: increasing logging to provide deep detail.</dd> 
<dt>--extra</dt> 
<dd>Enable extra/development/debugging features.</dd> 
<dt>--log</dt> 
<dd>Log level overrides, of the form &quot;log.ger.path={debug,info,warn,crit,error}&quot; This option can be specified multiple times.</dd> 
<dt>--logto</dt> 
<dd>File to log into; defaults to &quot;$TMPDIR/gnucash.trace&quot;; use &quot;stderr&quot; or &quot;stdout&quot; to write to the terminal.</dd>
</dl> <h2>FILES</h2>
<p><i>~/.gnucash/config.auto</i></p>
<p>Automatically generated per-user configuration file. DO NOT EDIT MANUALLY!</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>GNC_DEBUG</dt> 
<dd>Enable debugging output. This allows you to turn on the debugging earlier in the startup process than you can with <b>--debug.</b></dd> 
<dt>GUILE_LOAD_PATH</dt> 
<dd>An override for the <b>GnuCash</b> scheme load path. You shouldn't need to alter this. For more information see the README file.</dd> 
<dt>GNC_MODULE_PATH</dt> 
<dd>An override for the <b>GnuCash</b> scheme load path for <b>Gnucash</b> modules. You shouldn't need to alter this. For more information see the README file.</dd>
</dl> <h2>BUGS</h2>
<p><b>Please report any bugs using the bug reporting form on the</b> <b>GnuCash</b> web site.</p>
 <h2>SEE ALSO</h2>
<p><b>GnuCash</b> has extensive on-line help available from the &quot;help&quot; menu.</p>
<p>Additional information and the latest version is available at the web site: <b>https://www.gnucash.org</b></p>
 <h2>AUTHOR</h2>
<p>Robert Merkel &lt;rgmerk@mira.net&gt; wrote this manpage.</p>
<p><b>GnuCash</b> was written by Robin Clark, Linas Vepstas, and a cast of thousands.</p>
