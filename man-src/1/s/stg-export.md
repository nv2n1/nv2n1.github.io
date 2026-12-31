---

title: "stg-export(1)"
name: "stg-export"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-export/"
description: "stg-export – Export patches to a directory"
---

<p>stg-export – Export patches to a directory</p> <h2>SYNOPSIS</h2>
<pre><code>stg export [OPTIONS] [patch]...</code></pre><h2>DESCRIPTION</h2>
<p>Export a range of patches to a given directory in unified diff format. All applied patches are exported by default.</p>
<p>Patches are exported to <i>patches-&lt;branch&gt;</i> by default. The <i>--dir</i> option may be used to specify a different output directory.</p>
<p>The patch file output may be customized via a template file found at &quot;$GIT_DIR/patchexport.tmpl&quot;, &quot;~/.stgit/templates/patchexport.tmpl&quot;, or &quot;$(prefix)/share/stgit/templates&quot;. The following variables are supported in the template file:</p>
 <pre>%(description)s - patch description
%(shortdescr)s  - the first line of the patch description
%(longdescr)s   - the rest of the patch description, after the first line
%(diffstat)s    - the diff statistics
%(authname)s    - author name
%(authemail)s   - author email
%(authdate)s    - patch creation date (ISO-8601 format)
%(commname)s    - committer name
%(commemail)s   - committer email</pre> <h2>OPTIONS</h2>
<p>-b &lt;branch&gt;, --branch=&lt;branch&gt;</p>
<p>Use &lt;branch&gt; instead of current branch</p>
<p>-d &lt;dir&gt;, --dir=&lt;dir&gt;</p>
<p>Export patches to &lt;dir&gt; instead of the default</p>
<p>-p, --patch</p>
<p>Suffix patch file names with &quot;.patch&quot;</p>
<p>-e &lt;ext&gt;, --extension=&lt;ext&gt;</p>
<p>Suffix patch file names with &quot;.&lt;ext&gt;&quot;</p>
<p>-n, --numbered</p>
<p>Prefix patch file names with order numbers.</p>
<p>-t &lt;file&gt;, --template=&lt;file&gt;</p>
<p>Use &lt;file&gt; as template</p>
<p>-s, --stdout</p>
<p>Export to stdout instead of directory</p>
<p>-O &lt;option&gt;, --diff-opt=&lt;option&gt;</p>
<p>Pass additional &lt;option&gt; to <b>git diff</b>.</p><p>See the <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) man page. This option may be specified multiple times.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
