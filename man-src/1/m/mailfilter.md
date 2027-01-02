---
title: "mailfilter(1)"
name: "mailfilter"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mailfilter/"
description: "mailfilter – Filters e-mail, gets rid of spam"
---

<p>mailfilter – Filters e-mail, gets rid of spam</p> <h2>SYNOPSIS</h2>
<pre><code>mailfilter [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Mailfilter is a very flexible utility to get rid of unwanted spam mails, before having to go through the trouble of downloading them into the local computer. It offers support for one or many POP accounts and is especially useful for dialup connections via modem, ISDN, etc.</p>
<p>Mailfilter connects to any POP mail box and compares part of its content to a set of user defined filter rules. That way the spam gets deleted directly on the mail server.</p>
<p>With Mailfilter you can define your own filters (rules) to determine which e-mails should be delivered and which are considered waste. Rules are Regular Expressions, so you can make use of familiar options from other mail delivery programs such as <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1) for example.</p> <h2>RETURN VALUE</h2>
<p>The mailfilter program normally returns 0 but -1 if an error occurs. However, if it has been invoked with the return-value command line switch, it gives back a positive integer in case there are messages on the POP server. Empty POP accounts would then result in a return value of 0. Using the switch, mailfilter can be embedded into a shell script more easily.</p> <h2>CONFIGURATION</h2>
<p>The behaviour of Mailfilter is controlled by command-line options and a configuration file. The program will not start without it. Example configurations can be looked up in the <b>mailfilterex</b>(5) man page, in the INSTALL document or inside the doc/ directory of the Mailfilter distribution.</p>
<p>By default Mailfilter tries to read $HOME/.mailfilterrc to get all its settings from. This is the place where all changes should be made, unless it is explicitly specified otherwise. A comprehensive list of all supported options and keywords can be found in the <b>mailfilterrc</b>(5) man page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help information</dd> 
<dt><b>-L</b>, <b>--logfile</b>=<i>FILE</i></dt> 
<dd>Specify logfile location</dd> 
<dt><b>-M</b>, <b>--mailfilterrc</b>=<i>FILE</i></dt> 
<dd>Specify rcfile location</dd> 
<dt><b>-r</b>, <b>--return-value</b></dt> 
<dd>Enable additional return values</dd> 
<dt><b>-s</b>, <b>--skip-ssl-verify</b></dt> 
<dd>Skip verification of SSL certificates (Do not use unless you know better!)</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>Simulate deletes</dd> 
<dt><b>-i</b>, <b>--ignore-time-stamps</b></dt> 
<dd>Ignore invalid Message-ID time stamps (Do not use unless you know better!)</dd> 
<dt><b>-v</b>, <b>--verbose</b>=<i>LEVEL</i></dt> 
<dd>Specify level of verbosity</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mailfilterrc</b>(5), <b>mailfilterex</b>(5), <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2022 Andreas Bauer &lt;baueran@gmail.com&gt;</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
