---
title: "bos_setcellname(8)"
name: "bos_setcellname"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_setcellname/"
description: "bos_setcellname – Sets the cell's name in ThisCell and CellServDB"
---

<p>bos_setcellname – Sets the cell's name in ThisCell and CellServDB</p> <h2>SYNOPSIS</h2>
<p>bos setcellname -server &lt;machine name&gt; -name &lt;cell name&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos setc -s &lt;machine name&gt; -n &lt;cell name&gt; [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos setcellname</b> command establishes the cell's name and makes the server machine named by the <b>-server</b> argument a member of it, by recording the value of the <b>-name</b> argument in two files which it creates on the local disk:</p>
<ul> <li><i>/etc/openafs/server/ThisCell</i></li> <li><i>/etc/openafs/server/CellServDB</i>. The cell name appears on the first line in the file, preceded by the required &quot;&gt;&quot; symbol. The machine name specified with the <b>-server</b> argument appears on the second line along with its IP address as obtained from the cell's naming service. The machine is thus designated as the cell's first database server machine.</li>
</ul> <h2>CAUTIONS</h2>
<p>Issue this command only when the installing the cell's first AFS server machine. The <i>OpenAFS Quick Start Guide</i> explains how to copy over the <i>ThisCell</i> and <i>CellServDB</i> files from this or another appropriate machine during installation of additional server machines.</p>
<p>Be sure to choose a satisfactory cell name when issuing this command, because changing a cell's name is very complicated; for one thing, it requires changing every password in the Authentication Database. Consult the <i>OpenAFS Administration Guide</i> for advice on choosing a cell name.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to set the cell name in the <i>ThisCell</i> and <i>CellServDB</i> file. It is always the first machine installed in a cell. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-name</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Defines the cell name, using standard Internet domain name format (the actual domain name is usually appropriate). Examples are &quot;example.com&quot; for the Example Corporation and &quot;example.org&quot; for the Example Organization. It must match the value of the <b>-cell</b> argument, if that is provided.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command defines the cell name &quot;example.com&quot; in the <i>ThisCell</i> and <i>CellServDB</i> files on the machine &quot;fs1.example.com&quot; as it is installed as the cell's first server machine.</p>

<pre>   % bos setcellname -server fs1.example.com -name example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>Authorization checking is normally turned off during installation, which is the only recommended time to use this command; in this case no privilege is required. If authorization checking is turned on, the issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged in as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>CellServDB</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>ThisCell</b>(5), <b>UserList</b>(5), <b>bos</b>(8)</p>
<p>The <i>OpenAFS Quick Start Guide</i> at &lt;http://docs.openafs.org/QuickStartUnix/&gt;.</p>
<p>The <i>OpenAFS Administration Guide</i> at &lt;http://docs.openafs.org/AdminGuide/&gt;.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
