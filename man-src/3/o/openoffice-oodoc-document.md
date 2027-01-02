---
title: "OpenOffice::OODoc::Document(3)"
name: "openoffice-oodoc-document"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openoffice-oodoc-document/"
description: "OpenOffice::OODoc::Document – Top level component for content and layout processing"
---

<p>OpenOffice::OODoc::Document – Top level component for content and layout processing</p> <h2>SYNOPSIS</h2>
<pre><code>        # get an ODF file handler
        my $oofile = odfContainer("myfile.odt");
        # connect a content-focused document interface
        my $content = odfDocument
                        (
                        container =&gt; $oofile,
                        part =&gt; 'content'
                        );
        # connect a style-focused document interface
        my $styles = odfDocument
                        (
                        container =&gt; $oofile,
                        part =&gt; 'styles'
                        );
        # process any content and style element
        $content-&gt;appendParagraph
                        (
                        text =&gt; "An additional paragraph",
                        style =&gt; "BlueStyle"
                        );
        $styles-&gt;createStyle
                        (
                        "BlueStyle",
                        parent =&gt; 'Text body',
                        family =&gt; 'paragraph',
                        properties =&gt;
                                {
                                area            =&gt; 'text',
                                'fo:color'      =&gt; rgb2oo('blue')
                                }
                        );
        # commit the changes using the file handler
        $oofile-&gt;save;</code></pre><h2>DESCRIPTION</h2>
<p>This module defines the top level Document class, which is a connector allowing any kind of content and presentation processing. It inherits from OODoc::XPath, OODoc::Text, OODoc::Styles and OODoc::Image.</p>
<p>The most usual instruction to get access to any member of a document, with the exception if the metadata (meta.xml) should be something like:</p>

<pre>        my $doc = odfDocument([options]);
</pre>
<p>This constructor, if successful, returns an object that can be used (according to its &quot;member&quot; option) to process styles, images and text.</p>
<p>This module is designed simply to create objects which include all the functionality of OODoc::Text, OODoc::Image, OODoc::Styles and OODoc::XPath (which should not be called directly by applications).</p>
<p>For example</p>

<pre>        my $styles = odfDocument(file =&gt; &quot;source.odt&quot;, part =&gt; &quot;styles&quot;);
</pre>
<p>is generally better than</p>

<pre>        my styles = odfStyles(file =&gt; &quot;source.odt&quot;);
</pre>
<p>While OODoc::Document inherits all the methods and properties of these classes, its detailed documentation in essentially provided in the following manual pages:</p>

<pre>        OpenOffice::OODoc::Text         -&gt; text content
        OpenOffice::OODoc::Styles       -&gt; style &amp; layout
        OpenOffice::OODoc::Image        -&gt; graphic objects
        OpenOffice::OODoc::XPath        -&gt; common features &amp; low-level API
</pre>
<p>For example, the <b>appendParagraph()</b> and <b>createStyle()</b> methods used in the synopsis above are respectively described in OpenOffice::OODoc::Text and OpenOffice::OODoc::Styles.</p>
<p>The present manual page only describes those methods (there are very few) which combine layout and content processing.</p> <h3>Methods</h3>
<p><i>Constructor : OpenOffice::OODoc::Document-&gt;new(&lt;parameters&gt;)</i></p>

<pre>        Short Form: odfDocument(&lt;parameters&gt;) or odfConnector(&lt;parameters&gt;)
        
        See OpenOffice::OODoc::XPath-&gt;new (or odfXPath)
        
        Returns an OpenDocument connector, available for subsequent
        access to any element of a well-formed document.
        
        Knowing that the Document class is a derivative of the Text, Styles,
        Image, and XPath classes, ooDocument() implicitly executes the
        corresponding constructors. So all the options of these constuctors
        are available.
        
        If no &quot;part&quot; parameter is given, the member selected by default is
        &quot;content&quot; (see OODoc::XPath). The most generally used parts are
        &quot;content&quot; and &quot;styles&quot;.
</pre>
<p><i>createImageStyle(name [, options])</i></p>

<pre>        Creates a graphics style which is immediately usable. With no
        options, this method applies to the new style a &quot;reasonable&quot; set of
        characteristics which match fairly closely the default image
        presentation style in OpenOffice.org before any manual changes made
        by the user. An application can set its own options in the same way
        as createStyle in OODoc::Styles.
        The aim of this method is to minimise the amount of work involved in
        setting up the style, especially when the default values are close
        enough, and bearing in mind that an image must always be associated
        with a style to be displayed in a document.
        The code below shows a simple method of inserting an image into a
        document, in this case linked to a given paragraph (see
        createImageElement in OODoc::Image):
            my $anchor  = $doc-&gt;getParagraph(4);
            my $style   = $doc-&gt;createImageStyle(&quot;Photo&quot;);
            my $image   = $doc-&gt;createImageElement
                (
                &quot;Eiffel Tower&quot;,
                style           =&gt; &quot;Photo&quot;,
                attachment      =&gt; $anchor,
                size            =&gt; &quot;4cm, 12cm&quot;,
                import          =&gt; &quot;eiffel_tower.jpg&quot;
                );
        The 'properties' option is available for customizations, according
        to the OpenDocument naming rules. For example, the following
        instruction creates a style for centered images:
            $doc-&gt;createImageStyle
                (
                'Centered Image',
                properties =&gt;
                        {
                        'style:horizontal-pos' =&gt; 'center'
                        }
                );
</pre>
<p><i>createTextStyle(name [, options])</i></p>

<pre>        Creates a text style which is immediately usable and whose default
        characteristics are the &quot;Standard&quot; style in the document, even if no
        options are given.
        If the &quot;Standard&quot; style does not exist, a &quot;reasonable&quot; style is
        still created (this can happen in a document created from code and
        not by an interactive office software).
        An application can still pass all the options it wants in the same
        way as createStyle in OODoc::Styles.
</pre>
<p><i>removePageBreak(paragraph)</i></p>

<pre>        Removes the page break from the given paragraph (before or after).
        This method actually removes the page break attribute from the
        corresponding paragraph style. It does not remove paragraph styles
        which may have been created to carry page breaks, so its effects are
        not technically the reverse of setPageBreak(). Generally speaking,
        however, this should not be a problem. See setPageBreak() about the
        logic of handling page breaks.
</pre>
<p><i>setPageBreak(paragraph [, options])</i></p>

<pre>        Places a page break at the position of the given paragraph. By
        default, the page break is placed before the paragraph and no
        changes are made to the page style.
        You can place the page break after the paragraph using the option
            position =&gt; 'after'
        To use this method properly every time, you must remember that a
        page break is not a text element, but a style applied before or
        after the paragraph concerned. Putting a page break in front of or
        behind a paragraph actually means adding a &quot;page break before&quot; or
        &quot;page break after&quot; attribute to the paragraph's style. As always, a
        page break cannot appear in the text in keeping with the principle
        of separation of content and presentation. This however adds a
        slight complication, in that all paragraphs which use the same style
        will have the page break. Otherwise, if the paragraph has a named
        style (i.e. defined in styles.xml) and we are working in the body of
        the document (i.e. in content.xml), then this method will not work
        as it cannot access both XML members at the same time. There is
        however a solution (the one used by OpenOffice.org) which consists
        simply of creating a special style for the paragraph which takes the
        old paragraph style as a parent and has only a page break attribute
        (the old paragraph style is not modified). To do this, all you need
        is the option:
            style =&gt; style_name
        This option forces the creation of an automatic style with the given
        name (make sure none other exists with the same name) and which will
        only be used to carry the page break. Later on, you can of course
        apply other characteristics to the style using the updateStyle
        method in OODoc::Styles, but this is not recommended. It is better
        not to use page break styles for other purposes. The nature of the
        existing paragraph style dictates whether or not you create a page
        break style. If the paragraph style is a named style (i.e. defined
        in styles.xml and visible to the user), you must create a page break
        style, but if it already has an automatic style you must not. The
        quite rare but most complicated scenario is where the paragraph has
        an automatic style shared by several paragraphs. In this case you
        must then make copies of the styles using the methods in
        OODoc::Styles.
        A page break can allow you to change a page's style. You can do this
        with the option:
            page =&gt; page style
        in which you give the following page's style (i.e. the logical name
        of a master page. See OODoc::Styles). Remember that if the &quot;page&quot;
        option is given, the page break is forced before the paragraph (the
        &quot;position&quot; option does not work in this case).
</pre>
<p><i>style(object [, style])</i></p>

<pre>        Returns the style name of a text or graphics object. If the first
        argument is a &quot;master page&quot; (see OODoc::Styles), it even returns the
        associated &quot;page layout&quot;.
        Replaces the object's style if a style name is given as the second
        argument.
</pre> <h2>AUTHOR/COPYRIGHT</h2>
<p>Developer/Maintainer: Jean-Marie Gouarne &lt;http://jean.marie.gouarne.online.fr&gt;</p>
<p>Contact: jmgdoc@cpan.org</p>
<p>Copyright 2004-2008 by Genicorp, S.A. &lt;http://www.genicorp.com&gt;</p>
<p>Initial English version of the reference manual by Graeme A. Hunter (graeme.hunter@zen.co.uk).</p>
<p>License: GNU Lesser General Public License v2.1</p>
