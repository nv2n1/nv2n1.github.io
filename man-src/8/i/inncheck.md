---
title: "inncheck(8)"
name: "inncheck"
section: "8"
letter: "i"
url: "/docs/linux/man/8-inncheck/"
description: "inncheck – Check INN configuration and database files"
---

<p>inncheck – Check INN configuration and database files</p> <h2>SYNOPSIS</h2>
<pre><code>inncheck [-afqv] [--noperm | --perm] [--pedantic] [file | file=path ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>inncheck</b> examines various configuration files and databases and verifies things about them. Things verified depend on the file being checked, but generally are things like permissions, ownership, syntax errors in config files, etc.</p>
<p><b>inncheck</b> does not make changes to any files -- it just reports what it thinks may be wrong, and it is up to the operator to fix the problem</p>
<p>The set of files checked may be restricted by using <i>file</i> or <i>file</i><b>=</b><i>path</i> arguments. For example, putting &quot;incoming.conf&quot; causes only the <i>incoming.conf</i> file to be checked. Using &quot;incoming.conf=/tmp/incoming.conf&quot; on the command line will cause <b>inncheck</b> to only verify the <i>incoming.conf</i> file, and it will perform the checks on the <i>/tmp/incoming.conf</i> file instead of the default one. Setting a file path to an empty value like &quot;incoming.conf=&quot; will skip the check for that file (this only makes sense with <b>-a</b>, or no files will be checked at all).</p>
<p>Valid values for <i>file</i> are:</p>

<pre>    active
    control.ctl
    control.ctl.local
    expire.ctl
    incoming.conf
    inn.conf
    innfeed.conf
    moderators
    newsfeeds
    nntpsend.ctl
    passwd.nntp
    readers.conf
    storage.conf
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>If any <i>file</i> value or <i>file</i><b>=</b><i>path</i> pairs (see below) are given, then normally only the files they refer to are checked. Use the <b>-a</b> (or <b>--all</b>) flag to specify that <i>all</i> files should be checked regardless. In this case the form <i>file</i><b>=</b><i>path</i> will be the more useful.</dd> 
<dt><b>-f</b>, <b>--fix</b></dt> 
<dd>Use the <b>-f</b> flag (or <b>--fix</b>) to have <b>inncheck</b> print the appropriate <b>chown</b>/<b>chgrp</b>/<b>chmod</b> command necessary to fix a problem that it reports. Any other output lines will be prefixed with a hash sign (&quot;#&quot;) to make the output be valid input for a shell. Note that the <b>--perm</b> flag must be used as well when using this flag.</dd> 
<dt><b>--noperm</b></dt> 
<dd>To avoid doing any checking of file permissions or ownership, use the <b>--noperm</b> option.</dd> 
<dt><b>--pedantic</b></dt> 
<dd>Use the <b>--pedantic</b> option to get reports on things that are not necessarily wrong, but may indicate a bad configuration, such as <i>inn.conf</i> missing a key.</dd> 
<dt><b>--perm</b></dt> 
<dd><b>inncheck</b> checks all files for permission problems. If the <b>--perm</b> flag is used, then <i>only</i> the files specified by the <i>file</i> or <i>file</i><b>=</b><i>path</i> command line arguments will be checked for problems other than permission problems.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Use the <b>-q</b> option (or <b>--quiet</b>) to get less output.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Use the <b>-v</b> option (or <b>--verbose</b>) to get more verbose output.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To have <b>inncheck</b> check all files for syntax and permission problems simply run:</p>

<pre>    inncheck
</pre>
<p>It is recommended to run the following command to be aware of all the potential problems <b>inncheck</b> can detect:</p>

<pre>    inncheck -a --perm --pedantic
</pre>
<p>To have <b>inncheck</b> check all files for permission problems and to verify the syntax of the <i>active</i> and <i>incoming.conf</i> files, do:</p>

<pre>    inncheck --perm active incoming.conf
</pre>
<p>To fix the permissions problems noted in the output of the above command, modify it as follows:</p>

<pre>    inncheck -f --perm | sh
</pre>
<p>(Note that it is useless to mention the name of the two files since permission problems are checked on all files.)</p>
<p>To have <b>inncheck</b> check the test <i>newsfeeds</i> file in <i>/var/tmp/newsfeeds.testing</i>, do:</p>

<pre>    inncheck newsfeeds=/var/tmp/newsfeeds.testing
</pre>
<p>To have <b>inncheck</b> check all the files as it normally does, but to specify a different location for the <i>newsfeeds</i> file and omit checking of the <i>innfeed.conf</i> file, do:</p>

<pre>    inncheck -a newsfeeds=/var/tmp/newsfeeds.testing innfeed.conf=
</pre> <h2>BUGS</h2>
<p>If the <b>-f</b> and <b>--perm</b> options are used together, along with <b>-a</b> or some <i>file</i> or <i>file</i><b>=</b><i>path</i> arguments that refer to a file with a syntax problem, then the output will no longer be valid input for a shell.</p>
<p>In most cases, <b>inncheck</b> currently does not correctly understand option values spanning multiple lines. If you get error messages about runaway quotes, you either have to ignore them and check the correctness of the relevant lines yourself, or merge the value into a single line.</p> <h2>HISTORY</h2>
<p>Written by Brendan Kehoe &lt;brendan@cygnus.com&gt; and Rich Salz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active/">active</a>(5), <a href="/docs/linux/man/5-control-ctl/">control.ctl</a>(5), <a href="/docs/linux/man/5-expire-ctl/">expire.ctl</a>(5), <a href="/docs/linux/man/5-history/">history</a>(5), <a href="/docs/linux/man/5-incoming-conf/">incoming.conf</a>(5), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/5-innfeed-conf/">innfeed.conf</a>(5), <a href="/docs/linux/man/5-moderators/">moderators</a>(5), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5), <a href="/docs/linux/man/5-nntpsend-ctl/">nntpsend.ctl</a>(5), <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5), <a href="/docs/linux/man/5-storage-conf/">storage.conf</a>(5).</p>
