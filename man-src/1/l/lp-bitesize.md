---
title: "lp-bitesize(1)"
name: "lp-bitesize"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp-bitesize/"
description: "lp-bitesize – Add bitesize tag to bugs and add a comment."
---

<p>lp-bitesize – Add <b>bitesize</b> tag to bugs and add a comment.</p>
 <h2>SYNOPSIS</h2>
<pre><code>lp-bitesize &lt;bug number&gt;
lp-bitesize --help</code></pre><h2>DESCRIPTION</h2>
<p><b>lp-bitesize</b> adds a bitesize tag to the bug, if it's not there yet. It also adds a comment to the bug indicating that you are willing to help with fixing it. It checks for permission to operate on a given bug first, then perform required tasks on Launchpad.</p>
 <h2>OPTIONS</h2>
<p>Listed below are the command line options for <b>lp-bitesize</b>:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-l <i>INSTANCE</i>, <b>--lpinstance</b>=<i>INSTANCE</i></b></dt> 
<dd>Use the specified instance of Launchpad (e.g. &quot;staging&quot;), instead of the default of &quot;production&quot;.</dd> 
<dt><b>--no-conf</b></dt> 
<dd>Do not read any configuration files, or configuration from environment variables.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>All of the <b>CONFIGURATION VARIABLES</b> below are also supported as environment variables. Variables in the environment take precedence to those in configuration files.</p>
 <h2>CONFIGURATION VARIABLES</h2>
<p>The following variables can be set in the environment or in <b>ubuntu-dev-tools</b>(5) configuration files. In each case, the script-specific variable takes precedence over the package-wide variable.</p>
<dl> 
<dt><b>BITESIZE_LPINSTANCE</b>, <b>UBUNTUTOOLS_LPINSTANCE</b></dt> 
<dd>The default value for <b>--lpinstance</b>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ubuntu-dev-tools</b>(5)</p>
 <h2>AUTHORS</h2>
<p><b>lp-bitesize</b> and this manual page were written by Daniel Holbach &lt;daniel.holbach@canonical.com&gt;.</p>
<p>Both are released under the terms of the GNU General Public License, version 3.</p>
