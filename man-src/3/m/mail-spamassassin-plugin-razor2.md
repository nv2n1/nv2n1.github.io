---
title: "Mail::SpamAssassin::Plugin::Razor2(3)"
name: "mail-spamassassin-plugin-razor2"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-razor2/"
description: "Mail::SpamAssassin::Plugin::Razor2 – perform Razor check of messages"
---

<p>Mail::SpamAssassin::Plugin::Razor2 – perform Razor check of messages</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin     Mail::SpamAssassin::Plugin::Razor2</code></pre><h2>DESCRIPTION</h2>
<p>Vipul's Razor is a distributed, collaborative, spam detection and filtering network based on user submissions of spam. Detection is done with signatures that efficiently spot mutating spam content and user input is validated through reputation assignments.</p>
<p>See http://razor.sourceforge.net/ for more information about Razor.</p> <h2>DEPENDENCIES</h2>
<p>Razor2 requires the &quot;Razor2::Client::Agent&quot; Perl module to be installed.</p> <h2>RULE DEFINITIONS</h2>
<p>Razor2 calculates a signature for each part of a multipart message and then compares those signatures to a database of known spam signatures. The server returns a confidence value (0-100) for each part of the message. The part with the highest confidence value is used as the confidence value for the message.</p>
<p>The following eval rules are provided by this plugin:</p>

<pre> full   RULENAME   eval:check_razor2()
    Returns true if the confidence value of the message is greater than or equal to `min_cf` as defined in
    the Razor2 configuration file 'razor-agent.conf(1)'.
 full   RULENAME   eval:check_razor2_range(&lt;engine&gt;,&lt;min&gt;,&lt;max&gt;)
    &lt;engine&gt;  Engine number (4, 8 or '')
    &lt;min&gt;     Minimum confidence value (0-100)
    &lt;max&gt;     Maximum confidence value (0-100)
    Returns true if the spam confidence value for the message is greater than or equal to &lt;min&gt; and
    less than or equal to &lt;max&gt;. If &lt;engine&gt; is not specified, the engine with the highest
    confidence value is used.
</pre> <h2>USER SETTINGS</h2>
<dl> 
<dt>use_razor2 (0|1)		(default: 1)</dt> 
<dd>Whether to use Razor2, if it is available.</dd>
</dl> <h2>ADMINISTRATOR SETTINGS</h2>
<dl> 
<dt>razor_fork (0|1)		(default: 1)</dt> 
<dd>Instead of running Razor2 synchronously, fork separate process for it and read the results in later (similar to async DNS lookups). Increases throughput. Considered experimental on Windows, where default is 0.</dd> 
<dt>razor_timeout n		(default: 5)</dt> 
<dd>How many seconds you wait for Razor to complete before you go on without the results</dd> 
<dt>razor_config filename</dt> 
<dd>Define the filename used to store Razor's configuration settings. Currently this is left to Razor to decide.</dd>
</dl>
