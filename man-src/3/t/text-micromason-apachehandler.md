---
title: "Text::MicroMason::ApacheHandler(3)"
name: "text-micromason-apachehandler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-apachehandler/"
description: "Text::MicroMason::ApacheHandler – Use MicroMason from mod_perl"
---

<p>Text::MicroMason::ApacheHandler – Use MicroMason from mod_perl</p> <h2>SYNOPSIS</h2>
<p>In your httpd.conf or equivalent Apache configuration file:</p><pre><code>  PerlModule Text::MicroMason::ApacheHandler
  &lt;Files *.mm&gt;
    SetHandler perl-script
    PerlHandler Text::MicroMason::ApacheHandler
  &lt;/Files&gt;</code></pre><p>In your document root or other web-accessible directory:</p><pre><code>  &lt;% my $visitor = $r-&gt;connection-&gt;remote_host(); %&gt;
  &lt;html&gt;
    Hello there &lt;%= $visitor %&gt;! 
    The time is now &lt;%= localtime() %&gt;.
  &lt;/html&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>Caution:</b> This module is new, experimental, and incomplete. Not intended for production use. Interface subject to change. If you're interested in this capability, your feedback would be appreciated.</p> <h3>Configuration</h3>
<p>The following configuration parameters are supported:</p>
<dl> 
<dt>MicroMasonSyntax</dt> 
<dd> <pre>    PerlSetVar MicroMasonSyntax HTMLMason
    </pre> <p>Name of the syntax class that will compile the templates. Defaults to HTMLMason.</p> </dd> 
<dt>MicroMasonMixins</dt> 
<dd> <pre>    PerlAddVar MicroMasonMixins Safe
    PerlAddVar MicroMasonMixins CatchErrors
    </pre> <p>List of additional mixin classes to be enabled.</p> </dd> 
<dt>MicroMasonAttribs</dt> 
<dd> <pre>    PerlAddVar MicroMasonAttribs &quot;-AllowGlobals, allow_globals =&gt; '$r'&quot;
    </pre> <p>Allows for any set of attributes to be defined. Mixin names prefaced with a dash can also be included.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
