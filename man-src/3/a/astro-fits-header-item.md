---
title: "Astro::FITS::Header::Item(3)"
name: "astro-fits-header-item"
section: "3"
letter: "a"
url: "/docs/linux/man/3-astro-fits-header-item/"
description: "Astro::FITS::Header::Item – A card image from a FITS header"
---

<p>Astro::FITS::Header::Item – A card image from a FITS header</p> <h2>SYNOPSIS</h2>
<pre><code>  $item = new Astro::FITS::Header::Item( Card =&gt; $card );
  $item = new Astro::FITS::Header::Item( Keyword =&gt; $keyword,
                                         Value =&gt; $value,
                                         Comment =&gt; $comment,
                                         Type =&gt; 'int'
                                       );
  $value = $item-&gt;value();
  $comment = $item-&gt;comment();
  $card = $item-&gt;card();
  $card = "$item";</code></pre><h2>DESCRIPTION</h2>
<p>Stores information about a FITS header item (in the FITS standard these are called <b>Card Images</b>). FITS Card Images can be parsed and broken into their component keyword, values and comments. Card Images can also be created from its components keyword, value and comment.</p> <h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><b>new</b></dt> 
<dd>Create a new instance. Optionally can be given a hash containing information from a header item or the card image itself.  <pre>  $item = new Astro::FITS::Header::Item( Card =&gt; $card );
  $item = new Astro::FITS::Header::Item( Keyword =&gt; $keyword,
                                         Value =&gt; $value );
    </pre> <p>The list of allowed hash keys is documented in the <b>configure</b> method.</p> <p>Returns &quot;undef&quot; if the information supplied was insufficient to generate a valid header item.</p> </dd> 
<dt><b>copy</b></dt> 
<dd>Make a copy of an Astro::FITS::Header::Item object.  <pre>  $newitem = $item-&gt;copy;
    </pre> </dd>
</dl> <h3>Accessor Methods</h3>
<dl> 
<dt><b>keyword</b></dt> 
<dd>Return (or set) the value of the keyword associated with the FITS card.  <pre>  $keyword = $item-&gt;keyword();
  $item-&gt;keyword( $key );
    </pre> <p>When a new value is supplied any &quot;card&quot; in the cache is invalidated.</p> <p>Supplied value is always upper-cased.</p> </dd> 
<dt><b>value</b></dt> 
<dd>Return (or set) the value of the value associated with the FITS card.  <pre>  $value = $item-&gt;value();
  $item-&gt;value( $val );
    </pre> <p>When a new value is supplied any &quot;card&quot; in the cache is invalidated.</p> <p>If the value is an &quot;Astro::FITS::Header&quot; object, the type is automatically set to &quot;HEADER&quot;.</p> </dd> 
<dt><b>comment</b></dt> 
<dd>Return (or set) the value of the comment associated with the FITS card.  <pre>  $comment = $item-&gt;comment();
  $item-&gt;comment( $comment );
    </pre> <p>When a new value is supplied any &quot;card&quot; in the cache is invalidated.</p> </dd> 
<dt><b>type</b></dt> 
<dd>Return (or set) the value of the variable type associated with the FITS card.  <pre>  $type = $item-&gt;type();
  $item-&gt;type( &quot;INT&quot; );
    </pre> <p>Allowed types are &quot;LOGICAL&quot;, &quot;INT&quot;, &quot;FLOAT&quot;, &quot;STRING&quot;, &quot;COMMENT&quot;, &quot;HEADER&quot; and &quot;UNDEF&quot;.</p> <p>The special type, &quot;HEADER&quot;, is used to specify that this item refers to a subsidiary header (eg a header in an MEFITS file or a header in an NDF in an HDS container). See also the &quot;subhdrs&quot; method in &quot;Astro::FITS::Header&quot; for an alternative way of specifying a sub-header.</p> <p>The type is case-insensitive, but will always be returned up-cased.</p> </dd> 
<dt><b>card</b></dt> 
<dd>Return (or set) the 80 character header card associated with this object. It is created if there is no cached version.  <pre>  $card = $item-&gt;card();
    </pre> <p>If a new card is supplied it will only be accepted if it is 80 characters long or fewer. The string is padded with spaces if it is too short. No attempt (yet) )is made to shorten the string if it is too long since that may require a check to see if the value is a string that must be shortened with a closing single quote. Returns &quot;undef&quot; on assignment failure (else returns the supplied string).</p>  <pre>  $status = $item-&gt;card( $card );
    </pre> <p>&quot;undef&quot; is returned if there is insufficient information in the object to create a new card. Can assign &quot;undef&quot; to clear the cache.</p> <p>This method is called automatically when attempting to stringify the object.</p>  <pre> $card = &quot;$item&quot;;
    </pre> </dd>
</dl> <h3>General Methods</h3>
<dl> 
<dt><b>configure</b></dt> 
<dd>Configures the object from multiple pieces of information.  <pre>  $item-&gt;configure( %options );
    </pre> <p>Takes a hash as argument with the following keywords:</p> </dd>
</dl> <dl> 
<dt><b>Card</b></dt> 
<dd>If supplied, the value is assumed to be a standard 80 character FITS header card. This is sent to the &quot;parse_card&quot; method directly. Takes priority over any other key. <p>If it is an &quot;Astro::FITS::Header::Item&quot; it will be copied rather than parsed.</p> </dd> 
<dt><b>Keyword</b></dt> 
<dd>Used to specify the keyword associated with this object.</dd> 
<dt><b>Value</b></dt> 
<dd>Used to specify the value associated with this FITS item.</dd> 
<dt><b>Comment</b></dt> 
<dd>Used to specify the comment associated with this FITS item.</dd> 
<dt><b>Type</b></dt> 
<dd>Used to specify the variable type. See the &quot;type&quot; method for more details. A type will be guessed if one is not supplied. The guess may well be wrong.</dd>
</dl> <p>Does nothing if these keys are not supplied.</p> <dl> 
<dt><b>freeze</b></dt> 
<dd>Method to return a blessed reference to the object so that we can store ths object on disk using Data::Dumper module.</dd> 
<dt><b>parse_card</b></dt> 
<dd>Parse a FITS card image and store the keyword, value and comment into the object.  <pre>  ($key, $val, $com) = $item-&gt;parse_card( $card );
    </pre> <p>Returns an empty list on error.</p> </dd> 
<dt><b>equals</b></dt> 
<dd>Compares this Item with another and returns true if the keyword, value, type and comment are all equal.  <pre>  $isident = $item-&gt;equals( $item2 );
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>&quot;Astro::FITS::Header&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2009 Science and Technology Facilities Council. Copyright (C) 2001-2007 Particle Physics and Astronomy Research Council. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful,but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place,Suite 330, Boston, MA 02111-1307, USA</p> <h2>AUTHORS</h2>
<p>Tim Jenness &lt;t.jenness@jach.hawaii.edu&gt;, Alasdair Allan &lt;aa@astro.ex.ac.uk&gt;</p>
