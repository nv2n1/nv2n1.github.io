---
title: "libXrdSecgsiVOMS(1)"
name: "libxrdsecgsivoms"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libxrdsecgsivoms/"
description: "libXrdVoms – XRootD plug-in to extract VOMS attributes"
---

<p>libXrdVoms – XRootD plug-in to extract VOMS attributes</p> <h2>SYNOPSIS</h2>
<pre><code>sec.protparm gsi -vomsfun:libXrdVoms.so
sec.protparm gsi -vomsfunparms:options</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libXrdVoms</b> plug-in provides an implementation of the</p>

<pre>int XrdSecgsiVOMSFun(XrdSecEntity &amp;ent)
int XrdSecgsiVOMSInit(const char *cfg)</pre>
<p>functions making use of the official VOMS API libraries to validate and extract the VOMS attributes from a VOMS proxy.</p>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>
<p><b>certfmt={raw,pem,x509}</b></p>
<p>Certificate format: <b>raw</b> to be used with XrdCrypto tools; <b>pem</b> PEM base64 format (as in cert files); <b>x509</b>, as a STACK_OF(X509). Default: <b>raw</b>.</p>
<p><b>grpopt=opt</b></p>
<p>Defines how to use the group names information; <b>opt</b> is defined as <b>sel</b> * 10 + <b>which</b>, with <b>sel</b> either <b>0</b> (consider all the groups present in the VOMS extension) or <b>1</b> (select among those groups specified by the <b>grps</b> option; see below); <b>which</b> can be either <b>0</b> (take the first one) or <b>1</b> (take the last) or <b>2</b> (take all, comma separated, and created a vertically sliced tuple; see <b>NOTES</b> below).</p>
<p><b>grps=grp1[,grp2,...]</b></p>
<p>Group(s) for which the information is extracted; if specified, the grpopt <b>sel</b> is set to <b>1</b> regardless of the setting; see <b>NOTES</b> below.</p>
<p><b>vos=vo1[,vo2,...]</b></p>
<p>VOs to be considered; the first match is taken; see <b>NOTES</b> below.</p>
<p><b>grpfmt=fmtstring</b>, <b>rolefmt=fmtstring</b>, <b>vofmt=fmtstring</b></p>
<p>String to be used to format the content of XrdSecEntity::grps, XrdSecEntity::role, XrdSecEntity::vorg, respectively. These strings are optional and by default they are empty.</p>
<p>Recognized place holders in the above format strings:</p> 
<pre>&lt;r&gt;: role
&lt;g&gt;: group
&lt;vo&gt;: VO
&lt;an&gt;: Full Qualified Attribute Name</pre>
 <p>For example, rolefmt=&lt;g&gt;|grpfmt=&lt;r&gt;|vofmt=&quot;&lt;vo&gt; &lt;an&gt;&quot; will inverse the group and role, and will add a space and the FQAN in the vorg field of XrdSecEntity.</p>
<p><b>dbg</b></p>
<p>Force verbose mode.</p>
<p>Multiple options can be specified separated by '|<b>'.</b></p>
 <h2>NOTES</h2>
<p>Specifying <b>grps</b> or <b>vos</b> options forces a failure if the requested group and/or VO is not found. In this regard, this plug-in may act as a sort of authorization filter. Note that most refined authorization based on VOMS information may be achieved using the <b>libXrdSecgsiAuthzVO</b> plug-in distributed with XRootD.</p>
<p>Option 'all' for the group selection (which=2) will generated a vertically sliced tuple including VO, group and role fields. For example, the following VOMS attributes</p>

<pre>attribute : /atlas/de/Role=production/Capability=NULL
attribute : /atlas/de/Role=NULL/Capability=NULL
attribute : /atlas/Role=NULL/Capability=NULL</pre>
<p>would result in following content in the XrdSecEntity fields:</p>

<pre>vorg: atlas atlas atlas
grps: /atlas/de /atlas/de /atlas
role: producton NULL NULL</pre>
<p>The default XrdAcc will take its decision by checking in turn the triplets obtained slicing vertically this tuple.</p>
 <h2>EXAMPLES</h2>
<p>The following example shows how configure the plugin to select VO=cms, select the first group, use the PEM format for the proxy and switch on debugging; it shows also how to specify multiple options, either on the same line or on multiple lines.</p> 
<pre>sec.protparm gsi -vomsfun:libXrdVoms.so
sec.protparm gsi -vomsfunparms:grpopt=0|vos=cms|certfmt=pem
sec.protparm gsi -vomsfunparms:dbg</pre>
 <h2>FILES</h2>
<p>The plug-in files are</p>
<pre>lib64/libXrdVoms-4.so (or lib/libXrdVoms-4.so)
include/xrootd/private/XrdVoms/XrdVoms.hh</pre>
<p>and are typically available under <b>/usr</b>.</p>

 <h2>ENVIRONMENT</h2>
<p>The environment <b>X509_VOMS_DIR</b> must be set to a valid directory; this is typically <b>/etc/grid-security/vomsdir</b>.</p>
 <h2>DIAGNOSTICS</h2>
<p>The <b>libXrdVoms</b> plug-in requires <b>libvomsapi.so</b> and the openssl libraries. In case of load failure it may be useful to check with ldd if all the required dependencies are correctly resolved.</p>
 <h2>LICENSE</h2>
<p>LGPL; see http://www.gnu.org/licenses/.</p>
 <h2>AUTHOR AND SUPPORT</h2>
<p>The <b>libXrdVoms</b> plug-in has been implemented by Gerardo Ganis (Gerardo.Ganis@cern.ch). Any request for support should addressed via the project main web site <br/> https://github.com/gganis/vomsxrd</p>
<p> <br/> or via the XRootD support site <br/> https://github.com/xrootd/xrootd <br/>
</p>
