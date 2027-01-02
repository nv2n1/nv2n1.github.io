---
title: "Color::Library::Color(3)"
name: "color-library-color"
section: "3"
letter: "c"
url: "/docs/linux/man/3-color-library-color/"
description: "Color::Library::Color – Color entry for a Color::Library color dictionary"
---

<p>Color::Library::Color – Color entry for a Color::Library color dictionary</p> <h2>METHODS</h2>
<dl> 
<dt>$id = $color-&gt;id</dt> 
<dd>Returns the id of the color <p>A color id is in the format of &lt;dictionary_id:color_name&gt;, e.g.</p>  <pre>    svg:aliceblue
    x11:bisque2
    nbs-iscc-f:chromeyellow.66
    vaccc:darkspringyellow
    </pre> </dd> 
<dt>$name = $color-&gt;name</dt> 
<dd>Returns the name of the color, e.g.  <pre>    aliceblue
    bisque2
    chromeyellow
    darkspringyellow
    </pre> </dd> 
<dt>$title = $color-&gt;title</dt> 
<dd>Returns the title of the color, e.g.  <pre>    aliceblue
    bisque2
    chrome yellow
    Dark Spring-Yellow
    </pre> </dd> 
<dt>$dictionary = $color-&gt;dictionary</dt> 
<dd>Returns the Color::Library::Dictionary object that the color belongs to</dd> 
<dt>$hex = $color-&gt;hex</dt> 
<dd>Returns the hex value of the color, e.g.  <pre>    ff08ff
    eed5b7
    eaa221
    669900
    </pre> <p>Note that $hex does NOT include the leading #, for that use $color-&gt;html, $color-&gt;css, or $color-&gt;svg</p> </dd> 
<dt>$html = $color-&gt;html</dt> 
 
<dt>$css = $color-&gt;css</dt> 
 
<dt>$svg = $color-&gt;svg</dt> 
<dd>Returns the hex value of the color with a leading #, suitable for use in HTML, CSS, or SVG documents, e.g.  <pre>    #ff08ff
    #eed5b7
    #eaa221
    #669900
    </pre> </dd> 
<dt>$value = $color-&gt;value</dt> 
<dd>Returns the numeric value of the color, e.g.  <pre>    15792383
    15652279
    15376929
    6723840
    </pre> </dd> 
<dt>($r, $g, $b) = $color-&gt;rgb</dt> 
<dd>Returns r, g, and b values of the color as a 3 element list (list context), e.g.  <pre>    (240, 248, 255)
    </pre> </dd> 
<dt>$rgb = $color-&gt;rgb</dt> 
<dd>Returns r, g, and b values of the color in a 3 element array (scalar context), e.g.  <pre>    [ 240, 248, 255 ]
    </pre> </dd> 
<dt>$color = Color::Library::Color-&gt;new( id =&gt; $id, name =&gt; $name, title =&gt; $title, value =&gt; $value )</dt> 
 
<dt>$color = Color::Library::Color-&gt;new( { id =&gt; $id, name =&gt; $name, title =&gt; $title, value =&gt; $value } )</dt> 
 
<dt>$color = Color::Library::Color-&gt;new( [[ $id, $name, $title, $rgb, $hex, $value ]] )</dt> 
<dd>Returns a new Color::Library::Color object representing the specified color <p>You probably don't want/need to call this yourself</p> </dd>
</dl> <h3>FUNCTIONS</h3>
<dl> 
<dt>$hex = Color::Library::Color::rgb2hex( $rgb )</dt> 
 
<dt>$hex = Color::Library::Color::rgb2hex( $r, $g, $b )</dt> 
<dd>Converts an rgb value to its hex representation</dd> 
<dt>$value = Color::Library::Color::rgb2value( $rgb )</dt> 
 
<dt>$value = Color::Library::Color::rgb2value( $r, $g, $b )</dt> 
<dd>Converts an rgb value to its numeric representation</dd> 
<dt>$rgb = Color::Library::Color::value2rgb( $value )</dt> 
 
<dt>($r, $g, $b) = Color::Library::Color::value2rgb( $value )</dt> 
<dd>Converts a numeric color value to its rgb representation</dd> 
<dt>($r, $g, $b) = Color::Library::Color::parse_rgb_color( $hex )</dt> 
 
<dt>($r, $g, $b) = Color::Library::Color::parse_rgb_color( $value )</dt> 
<dd>Makes a best effort to convert a hex or numeric color value to its rgb representation</dd>
</dl>
