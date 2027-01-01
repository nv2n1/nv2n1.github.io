---

title: "djvuserve(1)"
name: "djvuserve"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djvuserve/"
description: "djvuserve – Generate indirect DjVu documents on the fly."
---

<p>djvuserve – Generate indirect DjVu documents on the fly.</p>
 <h2>DESCRIPTION</h2>
<p>Program <b>djvuserve</b> is a <small>CGI</small> program that can be executed by a <small>HTTP</small> server for serving DjVu documents. This program is able to convert a bundled multi-page document into an indirect document on the fly.</p>
 <h2>USING DJVUSERVE</h2>
<p>Program <b>djvuserve</b> must first be installed as a <small>CGI</small> program for your web server. There are several ways to achieve this. The Apache web server, for instance, often defines a specific directory for <small>CGI</small> programs using the <b>ScriptAlias</b> directive. Assume that the file <b>httpd.conf</b> contains the following line:</p>
<dl> 
 
<dd><b>ScriptAlias /cgi–bin/ </b><i>&quot;/var/www/cgi–bin&quot;</i></dd>
</dl>
<p>It is then sufficient to create a small executable shell script <i>/var/www/cgi–bin/</i><b>djvuserve</b> containing the following lines:</p>
<dl> 
 
<dd><b>#!/bin/sh</b> <br/> <b>exec </b><i>/full/path/to/</i><b>djvuserve</b></dd>
</dl>
<p>Suppose that a large bundled multi-page DjVu document is available at the following <small>URL.</small></p>
<dl> 
 
<dd><i>http</i><b></b><i>://server/dir/doc.djvu</i></dd>
</dl>
<p>The <small>CGI</small> program <b>djvuserve</b> lets you access this same document as an indirect multi-page DjVu document using the following <small>URL.</small></p>
<dl> 
 
<dd><i>http</i><b></b><i>://server</i><b>/cgi–bin/djvuserve/</b><i>dir/doc.djvu</i><b>/index.djvu</b></dd>
</dl>
<p>Serving indirect multi-page DjVu documents provides for efficiently browsing large document without transferring unnecessary pages over the network. See <b><a href="/docs/linux/man/1-djvu/">djvu</a>(1)</b> for more information.</p>
<p>Furthermore <b>djvuserve</b> searches certain keywords among the <small>CGI</small> arguments of the <small>URL.</small> The keyword <b>bundled</b> forces serving a bundled document using</p>
<dl> 
 
<dd><i>http</i><b></b><i>://server</i><b>/cgi–bin/djvuserve/</b><i>dir/doc.djvu</i><b>?bundled</b></dd>
</dl>
<p>The keyword <b>download</b> inserts a content disposition <small>HTTP</small> header that suggests to display a save dialog instead of displaying the document.</p>
<dl> 
 
<dd><i>http</i><b></b><i>://server</i><b>/cgi–bin/djvuserve/</b><i>dir/doc.djvu</i><b>?download</b></dd>
</dl> <h2>USING DJVUSERVE AS A HANDLER</h2>
<p>The Apache web server provides a way to automatically execute <b>djvuserve</b> for all DjVu documents. This can be achieved using the following directives in either the Apache configuration file or the <b>.htaccess</b> files.</p>
<dl> 
 
<dd><b>Action djvu-server /cgi–bin/djvuserve/</b> <br/> <b>AddHandler djvu-server .djvu</b></dd>
</dl>
<p>Apache then executes program <b>djvuserve</b> for serving all DjVu files. Providing the <small>URL</small> of DjVu file serves this DjVu file as usual, except that bundled multipage documents are converted to indirect documents on the fly. This convenience comes at the expense of the computational cost of executing <b>djvuserve</b> whenever a DjVu file is requested.</p>
 <h2>TECHNICAL DETAILS</h2>
<p>Program <b>djvuserve</b> provides a mean to directly access any component of a bundled multi-page DjVu document can be accessed using an extended <small>URL.</small> Suppose that the component file representing page 1 is named <b>p0001.djvu</b>. The following <small>URL</small> provides a direct access to this page:</p>
<dl> 
 
<dd><i>http</i><b></b><i>://server</i><b>/cgi–bin/djvuserve/</b><i>dir/doc.djvu</i><b>/p0001.djvu</b></dd>
</dl>
<p>It is preferred however to access individual pages using the <b>CGI</b> style arguments described in <b><a href="/docs/linux/man/1-nsdejavu/">nsdejavu</a></b>(1), as in the following <small>URL.</small></p>
<dl> 
 
<dd><i>http</i><b></b><i>://server</i><b>/cgi–bin/djvuserve/</b><i>dir/doc.djvu</i><b>?djvuopts&amp;page=12</b></dd>
</dl>
<p>The special component file name <b>index.djvu</b> is recognized as a request for the index of the corresponding indirect multi-page document. In fact, when you access a bundled document using <b>djvuserve</b>, the browser gets redirected to the following <small>URL:</small></p>
<dl> 
 
<dd><i>http</i><b></b><i>://server</i><b>/cgi–bin/djvuserve/</b><i>dir/doc.djvu</i><b>/index.djvu</b></dd>
</dl>
<p>and then behaves as if the bundled file was a directory containing the various component files of an equivalent indirect document.</p>
 <h2>ACCESS CONTROL</h2>
<p>Program <b>djvuserve</b>, like many <small>CGI</small> programs, bypasses a number of access protections established in a web server. Assume for instance that your web site contains DjVu files protected by a password. Program <b>djvuserve</b> knows nothing about this protection and will happily serve any DjVu file associated with a valid <small>URL.</small></p>
<p>Access control with <b>djvuserve</b> can be implemented by first remembering that the web server always executes program <b>djvuserve</b> via shell script <i>/var/www/cgi–bin/</i><b>djvuserve.</b></p>
<p>This script can decide to execute the real program <b>djvuserve</b> on the basis of the target filename available in the environment variable <small>PATH_TRANSLATED.</small></p>
<p>There can be several such scripts providing access to various collections of DjVu files. Each of these scripts can be password protected using the usual methods supported by your web server.</p>
 <h2>KNOWN BUGS</h2>
<p>Hyperlinks specified using a relative <small>URL</small> may not work with <b>djvuserve.</b> These <small>URLs</small> are relative to the <small>URL</small> of the DjVu document. Yet <b>djvuserve</b> changes the apparent document <small>URL</small> <i>http://server/dir/doc.djvu</i> into the more complicated <small>URL</small> <i>http://server</i><b>/cgi–bin/djvuserve/</b><i>dir/doc.djvu</i><b>/index.djvu.</b> The extra components change the interpretation of relative <small>URLs.</small></p>
 <h2>CREDITS</h2>
<p>This program was written by Leon Bottou &lt;leonb@users.sourceforge.com&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-djvu/">djvu</a></b>(1), <b><a href="/docs/linux/man/1-djvmcvt/">djvmcvt</a></b>(1), <b><a href="/docs/linux/man/1-nsdejavu/">nsdejavu</a></b>(1)</p>
