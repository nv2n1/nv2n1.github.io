---

title: "mha-dbrecover(1)"
name: "mha-dbrecover"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mha-dbrecover/"
description: "mha-dbrecover – rebuild a MHonArc archive database"
---

<p>mha-dbrecover – rebuild a MHonArc archive database</p> <h2>SYNOPSIS</h2>
<pre><code>mha-dbrecover [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mha-dbrecover</b> is a utility program that is part of the <b>MHonArc</b> software package. The program allows can be used to rebuild a <b>MHonArc</b> archive database from the HTML message files. This allows database recovery if the database gets corrupted or accidentally deleted.</p>
<p>The documentation for <b>MHonArc</b> is distributed in HTML format. Due to its size and organization, it is not suited for manpage format. Consult your system administrator for where the documentation has been installed, or see &quot;AVAILABILITY&quot; on where you can access the documentation on the web.</p> <h2>OPTIONS</h2>
<p><b>mha-dbrecover</b> takes all the options available to <b>mhonarc</b> along with the following additional options:</p>
<dl> 
<dt>&quot;-dbr-startnum&quot; <i>#</i></dt> 
<dd>The starting message number to recover data from. This option is useful if you have many message files in a directory, but you only want to recover a subset of the files. <p>If this option is not specified, the starting number is 0.</p> </dd> 
<dt>&quot;-dbr-endnum&quot; <i>#</i></dt> 
<dd>The ending message number to recover data from. This option is useful if you have many message files in a directory, but you only want to recover a subset of the files. <p>If this option is not specified, all messages starting from &quot;-dbr-startnum&quot; will be recovered.</p> </dd>
</dl>
<p><b>NOTE:</b> Only a subset of the options available to <b>mhonarc</b> are actually supported since many options are not applicable for recovering operations.</p> <h2>AVAILABILITY</h2>
<p>&lt;<i>http://www.mhonarc.org/</i>&gt;</p> <h2>AUTHOR</h2>
<p>Earl Hood, mhonarc@mhonarc.org</p>
<p>MHonArc comes with ABSOLUTELY NO WARRANTY and MHonArc may be copied only under the terms of the GNU General Public License, which may be found in the MHonArc distribution.</p>
