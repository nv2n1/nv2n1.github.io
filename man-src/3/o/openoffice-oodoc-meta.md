---
title: "OpenOffice::OODoc::Meta(3)"
name: "openoffice-oodoc-meta"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openoffice-oodoc-meta/"
description: "OpenOffice::OODoc::Meta – Access to document metadata"
---

<p>OpenOffice::OODoc::Meta – Access to document metadata</p> <h2>DESCRIPTION</h2>
<p>The OpenOffice::OODoc::Meta class is a specialist derivative of OpenOffice::OODoc::XPath for XML members which describe the metadata of ODF documents.</p> <h3>Methods</h3>
<p><i>Constructor : OpenOffice::OODoc::Meta-&gt;new(&lt;parameters&gt;)</i></p>

<pre>        Short Form: odfMeta(&lt;parameters&gt;)
        See OpenOffice::OODoc::XPath-&gt;new (or odfXPath)
        Returns an OpenDocument connector allowing subsequent access to
        the metadata of a well-formed, ODF-compliant document.
        
        The XML member loaded by default is 'meta.xml'.
        Example:
            $my meta    = odfMeta(file =&gt; 'document.odt');
        returns a new object which represents the metadata of the
        ODF document &quot;document.odt&quot;.
</pre>
<p><i>addKeyword(text)</i></p>

<pre>        Adds the given text to the list of document keywords if not already
        found.
        Example:
            $meta-&gt;addKeyword(&quot;document management&quot;);
            $meta-&gt;addKeyword(&quot;office&quot;);
            $meta-&gt;addKeyword(&quot;tech watch&quot;);
</pre>
<p><b><i>creation_date()</i></b><i></i></p>

<pre>        Without argument, returns the document's creation date in
        ISO-8601 format (i.e. the ODF-compliant date format).
        Example of returned value:
            2008-11-12T08:22:50
        The returned value can be converted in standard numeric time format
        with the ooTimelocal() function.
        With argument, inserts the given string (without checking) as the
        creation date. The argument, if any, must comply with the ODF
        (ISO-8601) date format. The ooLocaltime() function can be used in
        order to convert a regular Perl time() value in ODF.
        A conventional editing software should never changes this value, but
        this method allows the user to read or write it.
        See also date().
</pre>
<p><b><i>creator()</i></b><i></i></p>

<pre>        Without argument, returns the document creator's name. The creator
        is generally the author of the last update. See also initial_creator().
        With argument, modifies the document author's name.
</pre>
<p><b><i>date()</i></b><i></i></p>

<pre>        Without argument, returns the document's date of last modification,
        in ISO-8601 format.
        With argument, inserts the given string (without checking) as the
        last modification date. The argument, if any, must comply with the
        ODF date format (ISO-8601). The odfLocaltime() function can be used
        in order to convert a regular Perl time() value in ODF format.
        The returned value can be converted in standard numeric time format
        with the ooTimelocal() function.
</pre>
<p><b><i>description()</i></b><i></i></p>

<pre>        Without argument, returns the contents of the document properties
        &quot;Description&quot; field.
        With argument, inserts the given text in the &quot;Description&quot; field.
</pre>
<p><b><i>editing_cycles()</i></b><i></i></p>

<pre>        Without argument, returns the number of edit sessions (i.e. saves,
        under an ODF-compliant editing software). Or, technically, the number
        of versions.
        With argument, modifies this number without checking.
        
        See also increment_editing_cycles().
</pre>
<p><b><i>editing_duration()</i></b><i></i></p>

<pre>        Without argument, returns the total editing time for the document,
        in ISO-8601 date/time format.
        For example, the returned string can be:
            P2DT11H27M33S
        which in this case means that the document has been edited for 2
        days, 11 hours, 27 minutes and 33 seconds.
        With argument, forces a new value into this property without
        checking.
</pre>
<p><b><i>generator()</i></b><i></i></p>

<pre>        Without argument, returns a label representing the signature of the
        software which generated the document. Example of signature:
        &quot;OpenOffice.org/3.1$Unix OpenOffice.org_project/310m11$Build-9399&quot;
        With argument, inserts any signature.
</pre>
<p><b><i>getTemplate()</i></b><i></i></p>

<pre>        Returns information about the template that is linked to the current
        document, if any.
        In scalar context, the returned information is the location (URL) of
        the template, or undef if the document isn't linked to any template.
        In array context, the returned values are, in this order, the location
        of the template document, the date and time when the template was last
        modified prior to being used to create the current document, then the
        title of the template document.
        See also unlinkTemplate().
</pre>
<p><i>getUserProperty(name)</i></p>

<pre>        Retrieves the content of the user-defined property corresponding to the
        given name, if any.
        
        The argument may be an already retrieved user-defined property element
        reference instead of a name. 
        In scalar context, returns the value only.
        In array context, returns the data type (1st) and the value (2nd).
        Returns undef if the property is not defined.
        See also setUserProperty().
</pre>
<p><i>getUserPropertyElement(name)</i></p>

<pre>        Like getUserProperty(), but the return value is the user property
        element instead of its value and/or type. Returns undef if the given
        property is not defined (or if the given object is not a user-defined
        property element).
</pre>
<p><b><i>getUserPropertyElements()</i></b><i></i></p>

<pre>        Returns the list of all the existing user-defined property elements.
</pre>
<p><b><i>increment_editing_cycles()</i></b><i></i></p>

<pre>        Adds 1 to the editing cycle count that is stored in the document, and
        returns the new count. This count should be incremented each time
        the document is edited through an ODF-compliant application.
        
        See also editing_cycles().
</pre>
<p><b><i>initial_creator()</i></b><i></i></p>

<pre>        Like creator(), but apply to the creator of the first version of the
        document. The OOo desktop software never updates this value, but this
        method allows the user to read or write it.
</pre>
<p><b><i>keywords()</i></b><i></i></p>

<pre>        Without argument, returns a list of the document's keywords. In a
        list context, the result is a table where each element is a keyword.
        In a scalar context, the keywords are returned in a single character
        string, each of which is separated by a comma and a space.
        With arguments, adds a list of keywords to the existing one. The
        only checking carried out is to see if the keyword already exists,
        if so it is not added.
</pre>
<p><b><i>language()</i></b><i></i></p>

<pre>        Without argument, returns the content of the language variable.
        Example:
            fr_FR
        With argument, changes the content of this variable without
        checking.
</pre>
<p><i>removeKeyword(keyword)</i></p>

<pre>        Removes the given keyword if it exists.
</pre>
<p><i>removeUserProperty(name)</i></p>

<pre>        Deletes the user-defined property corresponding to the given name (does
        nothing if the given property is not defined in the document).
</pre>
<p><b><i>removeUserProperties()</i></b><i></i></p>

<pre>        Deletes all the existing user-defined properties and returns the number
        or really deleted elements (does nothing and returns 0 if no user
        property is defined in the document).
</pre>
<p><i>setUserProperty(name, type =&gt; value_type, value =&gt; text)</i></p>

<pre>        Creates or updates a user-defined property with the given data type and
        the given value.
        
        According to the ODF specification, the presently allowed data types in
        a meta property are float, date, time, boolean and string.
        However, the given type is not checked so the application can provide any
        abritrary type.
        While the consistency between the type and the value is not checked, the
        ODF compliance requires 'true' or 'false' for a boolean, and the ISO-8601
        format for a date (see odfLocaltime()).
        Example:
                $meta-&gt;setUserProperty
                        (
                        &quot;Approved&quot;,
                        type =&gt; 'boolean', value =&gt; 'false'
                        );
                $meta-&gt;setUserProperty
                        (
                        &quot;Circulation&quot;,
                        type =&gt; 'string', value =&gt; &quot;Internal&quot;
                        );
                $meta-&gt;setUserProperty
                        (
                        &quot;Release date&quot;,
                        type =&gt; 'date', value =&gt; '2010-01-01'
                        );
                $meta-&gt;setUserProperty
                        (
                        &quot;Release number&quot;,
                        type =&gt; 'float', value =&gt; 5.4
                        );
        
        The 'type' option allows one to change the data type of an existing user-
        defined property. However, if a new property is created without 'type'
        option, the 'string' type is selected by default.
        The return value reflects the new status of the user defined item,
        in the same format as with getUserProperty().
</pre>
<p><b><i>statistic()</i></b><i></i></p>

<pre>        Without argument, returns a hash which represents the entire
        &quot;statistics&quot; section of the metadata. The content depends on the
        type of document.
        Text
                'meta:table-count'      =&gt; number of tables
                'meta:image-count'      =&gt; number of images
                'meta:object-count'     =&gt; number of OLE objects
                'meta:page-count'       =&gt; number of pages
                'meta:paragraph-count'  =&gt; number of paragraphs
                'meta:word-count'       =&gt; number of words
                'meta:character-count'  =&gt; number of characters
        Spreadsheet
                'meta:table-count'      =&gt; number of sheets
                'meta:cell-count'       =&gt; number of non-empty cells
                'meta:object-count'     =&gt; number of objects (images, etc.)
        Example:
            my $meta    = odfMeta-&gt;new(&quot;invoice.ods&quot;);
            my %stat    = $meta-&gt;statistic;
            print       &quot;This invoice contains &quot; .
                &quot;$stat{'meta:cell-count'} cells and &quot;   .
                &quot;$stat{'meta:table-count'} pages\n&quot;;
        With arguments, you can modify (or falsify ?!) all or some of the
        statistical data and even create attributes which are not created by
        the office software. Arguments are passed in pairs [key =&gt; value] and
        handled without checking.
        Example:
            $meta-&gt;statistic
                ('meta:table-count' =&gt; '4', 'status' =&gt; 'OK');
        This example forces the number of tables to 4 (whatever the reality)
        and adds an arbitrary attribute 'status' with value 'OK'.
        
        Note : Such forced attributes do not upset the function of
        the office software which ignores them. They could therefore be useful
        in programs which handle documents out of reach of the end user.
        However, if such a document is then edited or updated by a typical
        end-user desktop application, these &quot;foreign&quot; attributes could be lost
        and and replaced by what this application considers to be the &quot;real&quot;
        values to those attributes it manages.
</pre>
<p><b><i>subject()</i></b><i></i></p>

<pre>        Without argument, returns the document's subject.
        With argument, adds a new subject to the document.
</pre>
<p><b><i>title()</i></b><i></i></p>

<pre>        Without argument, returns the document's title.
        With argument, adds a new title to the document.
</pre>
<p><b><i>unlinkTemplate()</i></b><i></i></p>

<pre>        Removes the reference to a template document, if any, ensuring that
        the document no longer depends on any external template.
</pre>
<p><b><i>user_defined()</i></b><i></i></p>

<pre>        Returns the list of the user defined fields of the document.
        The list is returned in the form of a hash elements whose keys represent
        the field names and whose values represent their content.
        By supplying a similar hash of elements as an argument, this method
        deletes and replaces the existing content. However, if the number of
        provided items is less than the numbers of existing user defined
        properties, the exceding properties are left unchanged.
        Warning: this method is deprecated. Newer methods such as
        setUserProperty(), getUserProperty(), removeUserProperties(),
        getUserPropertyElements(), and getUserPropertyElements() should be
        preferred.
</pre>
<p><b><i>version()</i></b><i></i></p>

<pre>        Synonym of editing_cycles().
</pre> <h3>Properties</h3>
<pre>        As for OpenOffice::OODoc::XPath
</pre> <h2>AUTHOR/COPYRIGHT</h2>
<p>Developer/Maintainer: Jean-Marie Gouarne &lt;http://jean.marie.gouarne.online.fr&gt;</p>
<p>Contact: jmgdoc@cpan.org</p>
<p>Copyright 2004-2010 by Genicorp, S.A. &lt;http://www.genicorp.com&gt;</p>
<p>Initial English version of the reference manual by Graeme A. Hunter (graeme.hunter@zen.co.uk).</p>
<p>License: GNU Lesser General Public License v2.1</p>
