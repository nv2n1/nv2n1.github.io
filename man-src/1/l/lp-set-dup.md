---
title: "lp-set-dup(1)"
name: "lp-set-dup"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp-set-dup/"
description: "lp-set-dup – mark one or more bugs as duplicate of another bug"
---

<p>lp-set-dup – mark one or more bugs as duplicate of another bug</p>
 <h2>SYNOPSIS</h2>
<pre><code>lp-set-dup [-f] &lt;main bug&gt; &lt;duplicate bug&gt; [&lt;duplicate bug&gt; ...]
lp-set-dup --help</code></pre><h2>DESCRIPTION</h2>
<p><b>lp-set-dup</b> allow to easily mark one or more bug as duplicate of another bug. It checks for permission to operate on a given bug first, then perform required tasks on Launchpad.</p>
 <h2>OPTIONS</h2>
<p>Listed below are the command line options for <b>lp-set-dup</b>:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-f</b></dt> 
<dd>Skip confirmation prompt.</dd> 
<dt><b>-l <i>INSTANCE</i>, <b>--lpinstance</b>=<i>INSTANCE</i></b></dt> 
<dd>Use the specified instance of Launchpad (e.g. &quot;staging&quot;), instead of the default of &quot;production&quot;.</dd> 
<dt><b>--no-conf</b></dt> 
<dd>Do not read any configuration files, or configuration from environment variables.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>All of the <b>CONFIGURATION VARIABLES</b> below are also supported as environment variables. Variables in the environment take precedence to those in configuration files.</p>
 <h2>CONFIGURATION VARIABLES</h2>
<p>The following variables can be set in the environment or in <b>ubuntu-dev-tools</b>(5) configuration files. In each case, the script-specific variable takes precedence over the package-wide variable.</p>
<dl> 
<dt><b>LP_SET_DUP_LPINSTANCE</b>, <b>UBUNTUTOOLS_LPINSTANCE</b></dt> 
<dd>The default value for <b>--lpinstance</b>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ubuntu-dev-tools</b>(5)</p>
 <h2>AUTHORS</h2>
<p><b>lp-set-dup</b> was written by Loïc Minier &lt;lool@dooz.org&gt;, and this manual page was written by Luca Falavigna &lt;dktrkranz@debian.org&gt;.</p>
<p>Both are released under the terms of the GNU General Public License, version 2.</p>
