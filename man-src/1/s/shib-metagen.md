---
title: "shib-metagen(1)"
name: "shib-metagen"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shib-metagen/"
description: "shib-metagen – Generate metadata for a Shibboleth SP"
---

<p>shib-metagen – Generate metadata for a Shibboleth SP</p> <h2>SYNOPSIS</h2>
<pre><code>shib-metagen [-12ADLNO] [-c cert [-c cert ...]]
[-e entity-id] [-f format [-f format ...]]
[-h host [-h host ...]] [-n host [-n host ...]]
[-l host-file] [-o organization]
[-a admin [-a admin ...]]
[-s support [-s support ...]]
[-t tech [-t tech ...]] [-u url]</code></pre><h2>DESCRIPTION</h2>
<p>Generate metadata for a Shibboleth SP. The metadata is printed to standard output. Most of the parameters are optional, but at least one of <b>-h</b> or <b>-n</b> must be given to specify the hostname to use in constructing URLs for the Shibboleth service for the SP. Other metadata can be added by using the other command-line parameters. Most parameters can be given multiple times.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1</b></dt> 
<dd>Generate SAML 1.0 metadata. The default, if neither <b>-1</b> nor <b>-2</b> is given, is to generate metadata for both SAML 1.0 and SAML 2.0.</dd> 
<dt><b>-2</b></dt> 
<dd>Generate SAML 2.0 metadata. The default, if neither <b>-1</b> nor <b>-2</b> is given, is to generate metadata for both SAML 1.0 and SAML 2.0.</dd> 
<dt><b>-A</b></dt> 
<dd>Include artifact metadata.</dd> 
<dt><b>-a</b> <i>admin</i></dt> 
<dd>An administrative contact for this Shibboleth SP. This option may be omitted, in which case administrative contact metadata is not included, or may be given multiple times to list multiple contacts. <i>admin</i> should be in the form &quot;<i>first</i>/<i>last</i>/<i>email</i>&quot; where <i>first</i> is the given name and <i>last</i> is the surname.</dd> 
<dt><b>-c</b> <i>cert</i></dt> 
<dd>Specifies the SSL certificate used to identify this Shibboleth SP. This option may be given multiple times to specify multiple certificates. If it is not given, the default certificate is <i>sp-cert.pem</i> in the current working directory.</dd> 
<dt><b>-D</b></dt> 
<dd>Include discovery service information in the metadata. By default, discovery service information is not included.</dd> 
<dt><b>-e</b> <i>entity-id</i></dt> 
<dd>The entity ID for this SP. This must be a unique identifier for this SP and must be a URL. If <b>-o</b> is given and <b>-u</b> is not given, <i>entity-id</i> is used as the URL for the organization running this Shibboleth SP. If it is not specified, it defaults to &quot;https://<i>host</i>/shibboleth&quot; where <i>host</i> is the argument to the first <b>-h</b> option.</dd> 
<dt><b>-f</b> <i>format</i></dt> 
<dd>Include this NameIDFormat in the metadata. This option may be given more than once.</dd> 
<dt><b>-h</b> <i>host</i></dt> 
<dd>A hostname for this SP (possibly a virtual host). Either this option, the <b>-n</b> option, or the <b>-l</b> option must be specified at least once. It should be repeated for every virtual host that responds to the Shibboleth protocol. <b>-h</b> should be used for hostnames or virtual hosts that use SSL.</dd> 
<dt><b>-L</b></dt> 
<dd>Include Single Logout information in the metadata. This is not included by default.</dd> 
<dt><b>-l</b> <i>host-list</i></dt> 
<dd>Read the list of hostnames for this SP from a file. Each line of the file will be treated as if it were passed as an argument to the <b>-h</b> option to specify a hostname or virtual host that responds to the Shibboleth protocol and uses SSL.</dd> 
<dt><b>-N</b></dt> 
<dd>Include NameID management information in the metadata. This is not included by default.</dd> 
<dt><b>-n</b> <i>host</i></dt> 
<dd>A hostname for this SP (possibly a virtual host). Either this option, the <b>-h</b>, or the <b>-l</b> option must be specified at least once. It should be repeated for every virtual host that responds to the Shibboleth protocol. <b>-n</b> should be used for hostnames or virtual hosts that do not use SSL to protect the Shibboleth communication.</dd> 
<dt><b>-O</b></dt> 
<dd>Include XML namespace declarations in the generated metadata. This is the default.</dd> 
<dt><b>-o</b> <i>organization</i></dt> 
<dd>The name of the organization that runs this Shibboleth SP. This option may be given only once and may be omitted, in which case organization metadata is not included. This is normally not necessary but may be used by other software systems for purposes such as displaying lists of entities with human-readable names.</dd> 
<dt><b>-s</b> <i>support</i></dt> 
<dd>A support contact for this Shibboleth SP. This option may be omitted, in which case support contact metadata is not included, or may be given multiple times to list multiple contacts. <i>support</i> should be in the form &quot;<i>first</i>/<i>last</i>/<i>email</i>&quot; where <i>first</i> is the given name and <i>last</i> is the surname.</dd> 
<dt><b>-t</b> <i>tech</i></dt> 
<dd>A technical contact for this Shibboleth SP. This option may be omitted, in which case technical contact metadata is not included, or may be given multiple times to list multiple contacts. <i>tech</i> should be in the form &quot;<i>first</i>/<i>last</i>/<i>email</i>&quot; where <i>first</i> is the given name and <i>last</i> is the surname.</dd> 
<dt><b>-u</b> <i>url</i></dt> 
<dd>Sets the URL for the organization. This information is only used if the <b>-o</b> option is also given to specify the name of the organization. If <b>-o</b> is given and <b>-u</b> is not given, the entity ID (set with <b>-e</b>) is used as the organization URL.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Russ Allbery for Debian GNU/Linux.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2011 Russ Allbery. This manual page is hereby placed into the public domain by its author.</p>
