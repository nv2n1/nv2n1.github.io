---
title: "OpenOffice::OODoc::Manifest(3)"
name: "openoffice-oodoc-manifest"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openoffice-oodoc-manifest/"
description: "OpenOffice::OODoc::Manifest – Access to document file descriptor"
---

<p>OpenOffice::OODoc::Manifest – Access to document file descriptor</p> <h2>DESCRIPTION</h2>
<p>The OpenOffice::OODoc::manifest class is a specialist derivative of OpenOffice::OODoc::XPath allowing access to the content descriptor of an OpenDocument or OpenOffice.org file.</p>
<p>For ordinary content processing applications, it's not absolutely necessary to control the manifest. Member imports or deletions (ex: <b>createImageElement()</b> in OpenOffice::OODoc::Image, <b>raw_delete()</b> in OpenOffice::OODoc::File) may make the real content inconsistent with the manifest. Up to now, the OpenOffice.org desktop suite don't worry about that. However, OpenOffice::OODoc::Manifest provides a few number of easy to use methods to get or set any entry in the manifest. In addition, it allows the users (at their own risks) to create or update any kind of special entry or mime type, without control. There is no automatic consistency check between the manifest and the real content (but this check and others could be easily developed with the combination of this module and the other ones).</p>
<p>The manifest (i.e. the &quot;META-INF/manifest.xml&quot; part of an ODF package) is a special member that describes the MIME types and the full internal paths of the other members.</p> <h3>Methods</h3>
<p><i>Constructor : OpenOffice::OODoc::Manifest-&gt;new(&lt;parameters&gt;)</i></p>

<pre>        Short Form: odfManifest(&lt;parameters&gt;)
        See OpenOffice::OODoc::XPath-&gt;new
        The XML member loaded by default is 'META-INF/manifest.xml'.
        Example:
            $my manifest = OpenOffice::OODoc::Manifest&gt;new
                                (
                                file    =&gt; 'document.odt'
                                );
        returns a new object which represents the member list of an
        ODF-compliant &quot;document.odt&quot; file.
</pre>
<p><i>getEntry($entry)</i></p>

<pre>        Returns the element (if any) corresponding to the given member.
        Example:
                my $element = $manifest-&gt;getEntry(&quot;content.xml&quot;);
        Returns the element describing the &quot;content.xml&quot; member of the
        file, if this element is defined.
</pre>
<p><b><i>getMainType()</i></b><i></i></p>

<pre>        Returns the main MIME type of the document.
        For example, this type is
        
                &quot;application/vnd.oasis.opendocument.text&quot;
                
        for an OpenDocument text file or
        
                &quot;application/vnd.oasis.opendocument.presentation&quot;
                
        for an OpenDocument presentation, or
         
                &quot;application/vnd.sun.xml.writer&quot;
                
        for an OpenOffice.org 1.0 text file, etc.
        
        See the Appendix C in the OASIS OpenDocument 1.0 specification
        for a complete list of OpenDocument-compliant MIME types.
</pre>
<p><i>getType($entry)</i></p>

<pre>        Returns the media (mime) type of the given member.
</pre>
<p><i>removeEntry($entry)</i></p>

<pre>        Deletes the named entry.
</pre>
<p><i>setEntry($entry, </i><i>$type</i><i>)</i></p>

<pre>        Sets the mime type of an entry element. If the element was not
        previously existing, it's created.
        Returns the new element in case of success, undef otherwise.
        Example:
                my $element = $manifest-&gt;setEntry
                                        (&quot;content.xml&quot;, &quot;text/xml&quot;);
        This instruction first creates (if needed) an entry for the member
        &quot;content.xml&quot; and sets its media type to &quot;text/xml&quot;.
</pre>
<p><i>setMainEntry($type)</i></p>

<pre>        Sets the main MIME type of the document.
        Risky; not for ordinary use. But nobody prevents you from giving
        a presentation or spreadsheet MIME type to a Writer document !
</pre> <h3>Properties</h3>
<pre>        As for OpenOffice::OODoc::XPath
</pre> <h3>Exported functions</h3>
<pre>        None
</pre> <h2>NOTES</h2>
<p>See <b>OpenOffice::OODoc::Notes</b>(3) for the footnote citations ([n]) included in this page.</p> <h2>AUTHOR/COPYRIGHT</h2>
<p>Developer/Maintainer: Jean-Marie Gouarne &lt;http://jean.marie.gouarne.online.fr&gt;</p>
<p>Contact: jmgdoc@cpan.org</p>
<p>Copyright 2004-2008 by Genicorp, S.A. &lt;http://www.genicorp.com&gt;</p>
<p>Initial English version of the reference manual by Graeme A. Hunter (graeme.hunter@zen.co.uk).</p>
<p>License: GNU Lesser General Public License v2.1</p>
