---
title: "gnunet-config(1)"
name: "gnunet-config"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-config/"
description: "gnunet-config – manipulate GNUnet configuration files and provide information on how GNUnet was built"
---

<p><code>gnunet-config</code> – manipulate GNUnet configuration files and provide information on how GNUnet was built</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-config</code></td> <td>[<code>-b</code> <var>BACKEND</var> | <code>--supported-backend=</code><var>BACKEND</var>] [<code>-C</code> | <code>--cflags</code>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-F</code> | <code>--full</code>] [<code>-f</code> | <code>--filename</code>] [<code>-h</code> | <code>--help</code>] [<code>-j</code> | <code>--libs</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-o</code> <var>OPTION</var> | <code>--option=</code><var>OPTION</var>] [<code>-p</code> | <code>--prefix</code>] [<code>-r</code> | <code>--rewrite</code>] [<code>-S</code> <code>-|-list-sections</code>] [<code>-s</code> <var>SECTION</var> | <code>--section=</code><var>SECTION</var>] [<code>-V</code> <var>VALUE</var> | <code>--value</code> <var>VALUE</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-config</code> can be used to read or modify GNUnet configuration files. It can also provide information to properly build applications on top of GNUnet, like appropriate values for CFLAGS or the installation prefix.</p>
<dl> 
<dt><code>-b</code> <var>BACKEND</var> | <code>--supported-backend=</code><var>BACKEND</var></dt> 
<dd>Tests whether the specified BACKEND is supported by the current installation. The backend must match the name of a plugin, e.g. &quot;namestore_postgres&quot; for the Postgres database backend of the &quot;NAMESTORE&quot; service. If the BACKEND is supported, gnunet-config will return a status code of 0 (success), otherwise 77 (unsupported). When this option is specified, no other options may be specified. Specifying this option together with other options will cause gnunet-config to return a status code of 1 (error).</dd> 
<dt><code>-C</code> | <code>--cflags</code></dt> 
<dd>Print an appropriate value for CFLAGS to compile applications on top of GNUnet.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-F</code> | <code>--full</code></dt> 
<dd>Write the full configuration, not just the deltas to the defaults.</dd> 
<dt><code>-f</code> | <code>--filename</code></dt> 
<dd>Try to perform expansions as if the option values represent filenames (will also be applied even if the option is not really a filename).</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-j</code> | <code>--libs</code></dt> 
<dd>Print an appropriate value for LIBS to compile applications on top of GNUnet.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-o</code> <var>OPTION</var> | <code>--option=</code><var>OPTION</var></dt> 
<dd>Which configuration option should be accessed or edited. Required to set a value. If not given, all values of a given section will be printed in the format &quot;OPTION = VALUE&quot;.</dd> 
<dt><code>-p</code> | <code>--prefix</code></dt> 
<dd>Print GNUnet's installation prefix (for example /usr/local.)</dd> 
<dt><code>-r</code> | <code>--rewrite</code></dt> 
<dd>Write the configuration to file, even if it did not change.</dd> 
<dt><code>-S</code> <code>-|-list-sections</code></dt> 
<dd>List available configuration sections for use with --section.</dd> 
<dt><code>-s</code> <var>SECTION</var> | <code>--section=</code><var>SECTION</var></dt> 
<dd>Which configuration section should be accessed or edited. Required option.</dd> 
<dt><code>-V</code> <var>VALUE</var> | <code>--value</code> <var>VALUE</var></dt> 
<dd>Configuration value to store in the given section under the given option. Must only be given together with -s and -o options.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
