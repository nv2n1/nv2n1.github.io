---

title: "afslog(1)"
name: "afslog"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afslog/"
description: "afslog – obtain AFS tokens"
---

<p><code>afslog</code> – obtain AFS tokens</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>afslog</code></td> <td>[<code>-h</code> | <code>--help</code>] [<code>--no-v5</code>] [<code>-u</code> | <code>--unlog</code>] [<code>-v</code> | <code>--verbose</code>] [<code>--version</code>] [<code>-c</code> <var>cell</var> | <code>--cell=</code><var>cell</var>] [<code>-k</code> <var>realm</var> | <code>--realm=</code><var>realm</var>] [<code>-P</code> <var>principal</var> | <code>--principal=</code><var>principal</var>] [<code>-p</code> <var>path</var> | <code>--file=</code><var>path</var>] [<var>cell</var> | <var>path ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>afslog</code> obtains AFS tokens for a number of cells. What cells to get tokens for can either be specified as an explicit list, as file paths to get tokens for, or be left unspecified, in which case <code>afslog</code> will use whatever magic <a href="/docs/linux/man/3-krb_afslog/">krb_afslog</a>(3) decides upon.</p>
<p>Supported options:</p>
<dl> 
<dt><code>--no-v5</code></dt> 
<dd>This makes <code>afslog</code> not try using Kerberos 5.</dd> 
<dt><code>-P</code> <var>principal</var>, <code>--principal</code> <var>principal</var></dt> 
<dd>select what Kerberos 5 principal to use.</dd> 
<dt><code>--cache</code> <var>cache</var></dt> 
<dd>select what Kerberos 5 credential cache to use. <code>--principal</code> overrides this option.</dd> 
<dt><code>-u</code>, <code>--unlog</code></dt> 
<dd>Destroy tokens instead of obtaining new. If this is specified, all other options are ignored (except for <code>--help</code> and <code>--version</code>).</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Adds more verbosity for what is actually going on.</dd> 
<dt><code>-c</code> <var>cell,</var> <code>--cell=</code><var>cell</var></dt> 
<dd>This specified one or more cell names to get tokens for.</dd> 
<dt><code>-k</code> <var>realm</var>, <code>--realm=</code><var>realm</var></dt> 
<dd>This is the Kerberos realm the AFS servers live in, this should normally not be specified.</dd> 
<dt><code>-p</code> <var>path</var>, <code>--file=</code><var>path</var></dt> 
<dd>This specified one or more file paths for which tokens should be obtained.</dd>
</dl>
<p>Instead of using <code>-c</code> and <code>-p</code>, you may also pass a list of cells and file paths after any other options. These arguments are considered files if they are either the strings “.” or “..” or they contain a slash, or if there exists a file by that name.</p> <h2>EXAMPLES</h2>
<p>Assuming that there is no file called “openafs.org” in the current directory, and that /afs/openafs.org points to that cell, the follwing should be identical:</p> <pre>$ afslog -c openafs.org
$ afslog openafs.org
$ afslog /afs/openafs.org/some/file</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-krb_afslog/">krb_afslog</a>(3)</p>
