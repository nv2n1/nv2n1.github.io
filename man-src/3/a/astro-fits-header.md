---
title: "Astro::FITS::Header(3)"
name: "astro-fits-header"
section: "3"
letter: "a"
url: "/docs/linux/man/3-astro-fits-header/"
description: "Astro::FITS::Header – Object Orientated interface to FITS HDUs"
---

<p>Astro::FITS::Header – Object Orientated interface to FITS HDUs</p> <h2>SYNOPSIS</h2>
<pre><code>  $header = new Astro::FITS::Header( Cards =&gt; \@array );</code></pre><h2>DESCRIPTION</h2>
<p>Stores information about a FITS header block in an object. Takes an hash with an array reference as an argument. The array should contain a list of FITS header cards as input.</p> <h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><b>new</b></dt> 
<dd>Create a new instance from an array of FITS header cards.  <pre>  $item = new Astro::FITS::Header( Cards =&gt; \@header );
    </pre> <p>returns a reference to a Header object. If you pass in no cards, you get the (required) first SIMPLE card for free.</p> </dd>
</dl> <h3>Accessor Methods</h3>
<dl> 
<dt><b>tiereturnsref</b></dt> 
<dd>Indicates whether the tied object should return multiple values as a single string joined by newline characters (false) or it should return a reference to an array containing all the values. <p>Only affects the tied interface.</p>  <pre>  tie %keywords, &quot;Astro::FITS::Header&quot;, $header, tiereturnsref =&gt; 1;
  $ref = $keywords{COMMENT};
    </pre> <p>Defaults to returning a single string in all cases (for backwards compatibility)</p> </dd> 
<dt><b>subhdrs</b></dt> 
<dd>Set or return the subheaders for a Header object. Arguments must be given as &quot;Astro::FITS::Header&quot; objects.  <pre>    $header-&gt;subhdrs(@hdrs);
    @hdrs = $header-&gt;subhdrs;
    </pre> <p>This method should be used when you have additional header components that should be associated with the primary header but they are not associated with a particular name, just an ordering.</p> <p>FITS headers that are associated with a name can be stored directly in the header using an &quot;Astro::FITS::Header::Item&quot; of type 'HEADER'.</p> </dd> 
<dt><b>item</b></dt> 
<dd>Returns a FITS::Header:Item object referenced by index, &quot;undef&quot; if it does not exist.  <pre>   $item = $header-&gt;item($index);
    </pre> </dd> 
<dt><b>get_wcs</b></dt> 
<dd>Returns a Starlink::AST FrameSet object representing the WCS of the FITS Header.  <pre>   $ast = $header-&gt;get_wcs();
    </pre> </dd> 
<dt><b>keyword</b></dt> 
<dd>Returns keyword referenced by index, &quot;undef&quot; if it does not exist.  <pre>   $keyword = $header-&gt;keyword($index);
    </pre> </dd> 
<dt><b>itembyname</b></dt> 
<dd>Returns an array of Header::Items for the requested keyword if called in list context, or the first matching Header::Item if called in scalar context. Returns &quot;undef&quot; if the keyword does not exist. The keyword may be a regular expression created with the &quot;qr&quot; operator.  <pre>   @items = $header-&gt;itembyname($keyword);
   $item = $header-&gt;itembyname($keyword);
    </pre> </dd> 
<dt><b>itembytype</b></dt> 
<dd>Returns an array of Header::Items for the requested type if called in list context, or the first matching Header::Item if called in scalar context. See &quot;Astro::FITS::Header::Item&quot; for a list of allowed types.  <pre>   @items = $header-&gt;itembytype( &quot;COMMENT&quot; );
   @items = $header-&gt;itembytype( &quot;HEADER&quot; );
   $item = $header-&gt;itembytype( &quot;INT&quot; );
    </pre> </dd> 
<dt><b>index</b></dt> 
<dd>Returns an array of indices for the requested keyword if called in list context, or an empty array if it does not exist. The keyword may be a regular expression created with the &quot;qr&quot; operator.  <pre>   @index = $header-&gt;index($keyword);
    </pre> <p>If called in scalar context it returns the first item in the array, or &quot;undef&quot; if the keyword does not exist.</p>  <pre>   $index = $header-&gt;index($keyword);
    </pre> </dd> 
<dt><b>value</b></dt> 
<dd>Returns an array of values for the requested keyword if called in list context, or an empty array if it does not exist. The keyword may be a regular expression created with the &quot;qr&quot; operator.  <pre>   @value = $header-&gt;value($keyword);
    </pre> <p>If called in scalar context it returns the first item in the array, or &quot;undef&quot; if the keyword does not exist.</p> </dd> 
<dt><b>comment</b></dt> 
<dd>Returns an array of comments for the requested keyword if called in list context, or an empty array if it does not exist. The keyword may be a regular expression created with the &quot;qr&quot; operator.  <pre>   @comment = $header-&gt;comment($keyword);
    </pre> <p>If called in scalar context it returns the first item in the array, or &quot;undef&quot; if the keyword does not exist.</p>  <pre>   $comment = $header-&gt;comment($keyword);
    </pre> </dd> 
<dt><b>insert</b></dt> 
<dd>Inserts a FITS header card object at position $index  <pre>   $header-&gt;insert($index, $item);
    </pre> <p>the object $item is not copied, multiple inserts of the same object mean that future modifications to the one instance of the inserted object will modify all inserted copies.</p> <p>The insert position can be negative.</p> </dd> 
<dt><b>replace</b></dt> 
<dd>Replace FITS header card at index $index with card $item  <pre>   $card = $header-&gt;replace($index, $item);
    </pre> <p>returns the replaced card.</p> </dd> 
<dt><b>remove</b></dt> 
<dd>Removes a FITS header card object at position $index  <pre>   $card = $header-&gt;remove($index);
    </pre> <p>returns the removed card.</p> </dd> 
<dt><b>replacebyname</b></dt> 
<dd>Replace FITS header cards with keyword $keyword with card $item  <pre>   $card = $header-&gt;replacebyname($keyword, $item);
    </pre> <p>returns the replaced card. The keyword may be a regular expression created with the &quot;qr&quot; operator.</p> </dd> 
<dt><b>removebyname</b></dt> 
<dd>Removes a FITS header card object by name  <pre>  @card = $header-&gt;removebyname($keyword);
    </pre> <p>returns the removed cards. The keyword may be a regular expression created with the &quot;qr&quot; operator.</p> </dd> 
<dt><b>splice</b></dt> 
<dd>Implements a standard splice operation for FITS headers  <pre>   @cards = $header-&gt;splice($offset [,$length [, @list]]);
   $last_card = $header-&gt;splice($offset [,$length [, @list]]);
    </pre> <p>Removes the FITS header cards from the header designated by $offset and $length, and replaces them with @list (if specified) which must be an array of FITS::Header::Item objects. Returns the cards removed. If offset is negative, counts from the end of the FITS header.</p> </dd> 
<dt><b>cards</b></dt> 
<dd>Return the object contents as an array of FITS cards.  <pre>  @array = $header-&gt;cards;
    </pre> </dd> 
<dt><b>sizeof</b></dt> 
<dd>Returns the highest index in use in the FITS header. To get the total number of header items, add 1.  <pre>  $number = $header-&gt;sizeof;
    </pre> </dd> 
<dt><b>allitems</b></dt> 
<dd>Returns the header as an array of FITS::Header:Item objects.  <pre>   @items = $header-&gt;allitems();
    </pre> </dd>
</dl> <h3>General Methods</h3>
<dl> 
<dt><b>configure</b></dt> 
<dd>Configures the object, takes an array of FITS header cards, an array of Astro::FITS::Header::Item objects or a simple hash as input. If you feed in nothing at all, it uses a default array containing just the SIMPLE card required at the top of all FITS files.  <pre>  $header-&gt;configure( Cards =&gt; \@array );
  $header-&gt;configure( Items =&gt; \@array );
  $header-&gt;configure( Hash =&gt; \%hash );
    </pre> <p>Does nothing if the array is not supplied. If the hash scheme is used and the hash contains the special key of SUBHEADERS pointing to an array of hashes, these will be read as proper sub headers. All other references in the hash will be ignored. Note that the default key order will be retained in the object created via the hash.</p> </dd> 
<dt><b>merge_primary</b></dt> 
<dd>Given the current header and a set of &quot;Astro::FITS::Header&quot; objects, return a merged FITS header (with the cards that have the same value and comment across all headers) along with, for each input, header objects containing all the header items that differ (including, by default, keys that are not present in all headers). Only the primary headers are merged, subheaders are ignored.  <pre> ($clone) = $headerr-&gt;merge_primary();
 ($same, @different) = $header-&gt;merge_primary( $fits1, $fits2, ...);
 ($same, @different) = $header-&gt;merge_primary( \%options, $fits1, $fits2 );
    </pre> <p>@different can be empty if all headers match (but see the &quot;force_return_diffs&quot; option) but if any headers are different there will always be the same number of headers in @different as supplied to the function (including the reference header). A clone of the input header (stripped of any subheaders) is returned if no comparison headers are supplied.</p> <p>In scalar context, just returns the merged header.</p>  <pre>  $merged = $header-&gt;merge_primary( @hdrs );
    </pre> <p>The options hash is itself optional. It contains the following keys:</p>  <pre> merge_unique - if an item is identical across multiple headers and only
                exists in those headers, propagate to the merged header rather
                than storing it in the difference headers.
 force_return_diffs - return an empty difference object per input header
                      even if there are no diffs
    </pre> </dd> 
<dt><b>freeze</b></dt> 
<dd>Method to return a blessed reference to the object so that we can store ths object on disk using Data::Dumper module.</dd> 
<dt><b>append</b></dt> 
<dd>Append or update a card.  <pre>  $header-&gt;append( $card );
    </pre> <p>This method can take either an Astro::FITS::Header::Item object, an Astro::FITS::Header object, or a reference to an array of Astro::FITS::Header::Item objects.</p> <p>In all cases, if the given Astro::FITS::Header::Item keyword exists in the header, then the value will be overwritten with the one passed to the method. Otherwise, the card will be appended to the end of the header.</p> <p>Nothing is returned.</p> </dd>
</dl> <h3>Operator Overloading</h3>
<p>These operators are overloaded:</p>
<dl> 
<dt><b>&quot;&quot;</b></dt> 
<dd>When the object is used in a string context the FITS header block is returned as a single string.</dd>
</dl> <h3>Private methods</h3>
<p>These methods are for internal use only.</p>
<dl> 
<dt><b>_rebuild_lookup</b></dt> 
<dd>Private function used to rebuild the lookup table after modifying the header block, its easier to do it this way than go through and add one to the indices of all header cards following the modified card.</dd>
</dl> <h2>TIED INTERFACE</h2>
<p>The &quot;FITS::Header&quot; object can also be tied to a hash:</p>

<pre>   use Astro::FITS::Header;
   $header = new Astro::FITS::Header( Cards =&gt; \@array );
   tie %hash, &quot;Astro::FITS::Header&quot;, $header
   $value = $hash{$keyword};
   $hash{$keyword} = $value;
   print &quot;keyword $keyword is present&quot; if exists $hash{$keyword};
   foreach my $key (keys %hash) {
      print &quot;$key = $hash{$key}\n&quot;;
   }
</pre> <h3>Basic hash translation</h3>
<p>Header value type is determined on-the-fly by parsing of the input values. Anything that parses as a number or a logical is converted to that before being put in a card (but see below).</p>
<p>Per-card comment fields can be accessed using the tied interface by specifying a key name of &quot;key_COMMENT&quot;. This works because in general &quot;_COMMENT&quot; is too long to be confused with a normal key name.</p>

<pre>  $comment = $hdr{CRPIX1_COMMENT};
</pre>
<p>will return the comment associated with CRPIX1 header item. The comment can be modified in the same way:</p>

<pre>  $hdr{CRPIX1_COMMENT} = &quot;An axis&quot;;
</pre>
<p>You can also modify the comment by slash-delimiting it when setting the associated keyword:</p>

<pre>  $hdr{CRPIX1} = &quot;34 / Set this field manually&quot;;
</pre>
<p>If you want an actual slash character in your string field you must escape it with a backslash. (If you're in double quotes you have to use a double backslash):</p>

<pre>  $hdr{SLASHSTR} = 'foo\/bar / field contains &quot;foo/bar&quot;';
</pre>
<p>Keywords are CaSE-inNSEnSiTIvE, unlike normal hash keywords. All keywords are translated to upper case internally, per the FITS standard.</p>
<p>Aside from the SIMPLE and END keywords, which are automagically placed at the beginning and end of the header respectively, keywords are included in the header in the order received. This gives you a modicum of control over card order, but if you actually care what order they're in, you probably don't want the tied interface.</p> <h3>Comment cards</h3>
<p>Comment cards are a special case because they have no normal value and their comment field is treated as the hash value. The keywords &quot;COMMENT&quot; and &quot;HISTORY&quot; are magic and refer to comment cards; nearly all other keywords create normal valued cards. (see &quot;SIMPLE and END cards&quot;, below).</p> <h3>Multi-card values</h3>
<p>Multiline string values are broken up, one card per line in the string. Extra-long string values are handled gracefully: they get split among multiple cards, with a backslash at the end of each card image. They're transparently reassembled when you access the data, so that there is a strong analogy between multiline string values and multiple cards.</p>
<p>In general, appending to hash entries that look like strings does what you think it should. In particular, comment cards have a newline appended automatically on FETCH, so that</p>

<pre>  $hash{HISTORY} .= &quot;Added multi-line string support&quot;;
</pre>
<p>adds a new HISTORY comment card, while</p>

<pre>  $hash{TELESCOP} .= &quot; dome B&quot;;
</pre>
<p>only modifies an existing TELESCOP card.</p>
<p>You can make multi-line values by feeding in newline-delimited strings, or by assigning from an array ref. If you ask for a tag that has a multiline value it's always expanded to a multiline string, even if you fed in an array ref to start with. That's by design: multiline string expansion often acts as though you are getting just the first value back out, because perl string-to-number conversion stops at the first newline. So:</p>

<pre>  $hash{CDELT1} = [3,4,5];
  print $hash{CDELT1} + 99,&quot;\n$hash{CDELT1}&quot;;
</pre>
<p>prints &quot;102\n3\n4\n5&quot;, and then</p>

<pre>  $hash{CDELT1}++;
  print $hash{CDELT1};
</pre>
<p>prints &quot;4&quot;.</p>
<p>In short, most of the time you get what you want. But you can always fall back on the non-tied interface by calling methods like so:</p>

<pre>  ((tied $hash)-&gt;method())
</pre>
<p>If you prefer to have multi-valued items automagically become array refs, then you can get that behavior using the &quot;tiereturnsref&quot; method:</p>

<pre>  tie %keywords, &quot;Astro::FITS::Header&quot;, $header, tiereturnsref =&gt; 1;
</pre>
<p>When tiereturnsref is true, multi-valued items will be returned via a reference to an array (ties do not respect calling context). Note that if this is configured you will have to test each return value to see whether it is returning a real value or a reference to an array if you are not sure whether there will be more than one card with a duplicate name.</p> <h3>Type forcing</h3>
<p>Because perl uses behind-the-scenes typing, there is an ambiguity between strings and numeric and/or logical values: sometimes you want to create a STRING card whose value could parse as a number or as a logical value, and perl kindly parses it into a number for you. To force string evaluation, feed in a trivial array ref:</p>

<pre>  $hash{NUMSTR} = 123;     # generates an INT card containing 123.
  $hash{NUMSTR} = &quot;123&quot;;   # generates an INT card containing 123.
  $hash{NUMSTR} = [&quot;123&quot;]; # generates a STRING card containing &quot;123&quot;.
  $hash{NUMSTR} = [123];   # generates a STRING card containing &quot;123&quot;.
  $hash{ALPHA} = &quot;T&quot;;      # generates a LOGICAL card containing T.
  $hash{ALPHA} = [&quot;T&quot;];    # generates a STRING card containing &quot;T&quot;.
</pre>
<p>Calls to <b>keys()</b> or <b>each()</b> will, by default, return the keywords in the order in which they appear in the header.</p> <h3>Sub-headers</h3>
<p>When the key refers to a subheader entry (ie an item of type &quot;HEADER&quot;), a hash reference is returned. If a hash reference is stored in a value it is converted to a &quot;Astro::FITS::Header&quot; object.</p>
<p>If the special key &quot;SUBHEADERS&quot; is used, it will return the array of subheaders, (as stored using the &quot;subhdrs&quot; method) each of which will be tied to a hash. Subheaders can be stored using normal array operations.</p> <h3>SIMPLE and END cards</h3>
<p>No FITS interface would becomplete without special cases.</p>
<p>When you assign to SIMPLE or END, the tied interface ensures that they are first or last, respectively, in the deck -- as the FITS standard requires. Other cards are inserted in between the first and last elements, in the order that you define them.</p>
<p>The SIMPLE card is forced to FITS LOGICAL (boolean) type. The FITS standard forbids you from setting it to F, but you can if you want -- we're not the FITS police.</p>
<p>The END card is forced to a null type, so any value you assign to it will fall on the floor. If present in the deck, the END keyword always contains the value &quot; &quot;, which is both more-or-less invisible when printed and also true -- so you can test the return value to see if an END card is present.</p>
<p>SIMPLE and END come pre-defined from the constructor. If for some nefarious reason you want to remove them you must explicitly do so with &quot;delete&quot; or the appropriate method call from the object interface.</p> <h2>SEE ALSO</h2>
<p>&quot;Astro::FITS::Header::Item&quot;, &quot;Starlink::AST&quot;, &quot;Astro::FITS::Header::CFITSIO&quot;, &quot;Astro::FITS::Header::Item::NDF&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2011 Science and Technology Facilties Council. Copyright (C) 2001-2007 Particle Physics and Astronomy Research Council and portions Copyright (C) 2002 Southwest Research Institute. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful,but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place,Suite 330, Boston, MA 02111-1307, USA</p> <h2>AUTHORS</h2>
<p>Alasdair Allan &lt;aa@astro.ex.ac.uk&gt;, Tim Jenness &lt;t.jenness@jach.hawaii.edu&gt;, Craig DeForest &lt;deforest@boulder.swri.edu&gt;, Jim Lewis &lt;jrl@ast.cam.ac.uk&gt;, Brad Cavanagh &lt;b.cavanagh@jach.hawaii.edu&gt;</p>
