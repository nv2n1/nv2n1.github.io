---
title: "gopherrc(5)"
name: "gopherrc"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gopherrc/"
description: "gopherrc – configuration file for gopher(1)"
---

<p>gopherrc – configuration file for gopher(1)</p> <h2>DESCRIPTION</h2>
<p>The <b>gopherrc</b> file contains a list of directives that alter the behaviour of the <b>gopher(1)</b> client. It is composed of lines of the form:</p>
<dl> 
 
<dd><i>Token: Value</i></dd>
</dl>
<p>Tokens are case insensitive and the value field will change, depending on the token. A pound sign (&quot;#&quot;) at the beginning of a line signifies a comment line.</p>
<p>Gopherrc files are used in a number of places. There is a global gopherrc file (called gopherrc). This is usually placed in a systemwide directory. A file with the same format called remotegopher.rc is also used by the gopher client when using the -r switch.</p>
<p>Also, an individual has their own customized version of this file in their home directory in the file .gopherrc. On VMS this file is called GOPHERRC.</p>
<p>All of these files use the format described below.</p>
<p>Most people will set the values in this file by pressing the 'O' key to set options in the curses gopher client, rather than editing this file directly. People considering editing this file on VMS should make sure their editor preserves the Stream_LF format of the file.</p>
<p><i>Quick pseudo grammar</i></p>

<dl> 
 
<dd> <pre>map: &lt;content type&gt;,&lt;display command&gt;,&lt;print command&gt;
SearchBolding: &lt;yes|no&gt;
Bookmarks:
&lt;bookmarks&gt;
    </pre> </dd>
</dl>
<p>The following tokens are recognized</p>
<dl> 
<dt><i>map:</i></dt> 

</dl>
<p>maps a content type (such as text/plain, or image/gif) to commands to execute for displaying the document or printing the document, i.e.</p>
<p>The content type, display command, and printing command are separated by commas.</p>
<p>The sequence of %s is replaced with the filename of a temporary file containing the document to be printed or viewed.</p>
<p>If the command starts with the vertical bar (|) the command will be executed immediately and the document will be sent to the commands standard input. Note this feature does not work on VMS.</p>
<p>If the display command is set to 'builtin', then the text file pager inside the gopher client will be used to display the item.</p>

<dl> 
<dt><i>SearchBolding:</i></dt> 

</dl>
<p>controls the clients display of search terms. If the value is 'yes', then search words will be bolded. Otherwise they'll be left alone.</p>

<dl> 
<dt><i>Bookmarks:</i></dt> 

</dl>
<p>The bookmarks in .link format follow. For more information on the format of a .link file, consult the gopherd(8) manual page.</p>

<p><i>Sample gopherrc file:</i></p>
<p> <br/> map: text/plain,builtin,lpr %s <br/> map: image/gif,xv %s, <br/> Bookmarks: <br/> Type=1 <br/> Name=Bookmark #1 <br/> Host=gopher.tc.umn.edu <br/> Port=70 <br/> Path= <br/> # <br/> Type=0+ <br/> Name=textfile <br/> Host=foo.com <br/> Path=0/readme <br/> Port=70</p>
 <h2>SEE ALSO</h2>
<p><i>Media Type Registration Procedure</i>, March 1994, RFC 1590 <i>gopher(1),</i>gopherd(8)</p>
