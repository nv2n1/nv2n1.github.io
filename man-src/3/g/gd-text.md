---
title: "GD::Text(3)"
name: "gd-text"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-text/"
description: "GD::Text – Text utilities for use with GD"
---

<p>GD::Text – Text utilities for use with GD</p> <h2>SYNOPSIS</h2>
<pre><code>  use GD;
  use GD::Text;
  my $gd_text = GD::Text-&gt;new() or die GD::Text::error();
  $gd_text-&gt;set_font('funny.ttf', 12) or die $gd_text-&gt;error;
  $gd_text-&gt;set_font(gdTinyFont);
  $gd_text-&gt;set_font(GD::Font::Tiny);
  ...
  $gd_text-&gt;set_text($string);
  my ($w, $h) = $gd_text-&gt;get('width', 'height');
  if ($gd_text-&gt;is_ttf)
  {
      ...
  }</code></pre><p>Or alternatively</p><pre><code>  my $gd_text = GD::Text-&gt;new(
        text =&gt; 'Some text',
        font =&gt; 'funny.ttf',
        ptsize =&gt; 14,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a font-independent way of dealing with text in GD, for use with the GD::Text::* modules and GD::Graph.</p> <h2>NOTES</h2>
<p>As with all Modules for Perl: Please stick to using the interface. If you try to fiddle too much with knowledge of the internals of this module, you could get burned. I may change them at any time.</p>
<p>You can only use TrueType fonts with version of GD &gt; 1.20, and then only if compiled with support for this. If you attempt to do it anyway, you will get errors.</p>
<p>If you want to refer to builtin GD fonts by their short name (&quot;gdTinyFont&quot;, &quot;gdGiantFont&quot;), you will need to &quot;use&quot; the GD module as well as one the GD::Text modules, because it is GD that exports those names into your name space. If you don't like that, use the longer alternatives (&quot;GD::Font-&quot;Giant&gt;) instead.</p> <h2>METHODS</h2> <h3>GD::Text-&gt;new( attrib =&gt; value, ... )</h3>
<p>Create a new object. See the set() method for attributes.</p> <h3><b>GD::Text::error()</b> or $gd_text-&gt;<b>error()</b>;</h3>
<p>Return the last error that occurred in the class. This may be imperfect.</p> <h3>$gd_text-&gt;set_font( font, size )</h3>
<p>Set the font to use for this string. The arguments are either a GD builtin font (like gdSmallFont or GD::Font-&gt;Small) or the name of a TrueType font file and the size of the font to use. See also &quot;font_path&quot;.</p>
<p>If you are not using an absolute path to the font file, you can leave of the .ttf file extension, but you have to append it for absolute paths:</p>

<pre>  $gd_text-&gt;set_font('arial', 12);
  # but
  $gd_text-&gt;set_font('/usr/fonts/arial.ttf', 12);
</pre>
<p>The first argument can be a reference to an array of fonts. The first font from the array that can be found will be used. This allows you to do something like</p>

<pre>  $gd_text-&gt;font_path( '/usr/share/fonts:/usr/fonts');
  $gd_text-&gt;set_font(
    ['verdana', 'arial', gdMediumBoldFont], 14);
</pre>
<p>if you'd prefer verdana to be used, would be satisfied with arial, but if none of that is available just want to make sure you can fall back on something that will be available.</p>
<p>Returns true on success, false on error.</p>

<pre>    elsif ($OS =~ /^MacOS/i)   
    { 
        # Check for absolute path
        $font =~ /:/ and $font !~ /^:/ and return $font;
        $psep = ':';
        $dsep = ',';
    }
    elsif ($OS =~ /^AmigaOS/i) 
    { 
        # What's an absolute path here? 
        $psep = '/';
        $dsep = ':'; # XXX ?
    }
    elsif ($OS =~ /^VMS/i)
    { 
        # What's an absolute path here? 
        $psep = '/';
        $dsep = ':';
    }
</pre> <h3>$gd_text-&gt;set_text('some text')</h3>
<p>Set the text to operate on. Returns true on success and false on error.</p> <h3>$gd_text-&gt;set( attrib =&gt; value, ... )</h3>
<p>The set method provides a convenience replacement for the various other set_xxx() methods. Valid attributes are:</p>
<dl> 
<dt>text</dt> 
<dd>The text to operate on, see also set_text().</dd> 
<dt>font, ptsize</dt> 
<dd>The font to use and the point size. The point size is only used for TrueType fonts. Also see set_font().</dd>
</dl>
<p>Returns true on success, false on any error, even if it was partially successful. When an error is returned, no guarantees are given about the correctness of the attributes.</p> <h3>$gd_text-&gt;get( attrib, ... )</h3>
<p>Get the value of an attribute. Return a list of the attribute values in list context, and the value of the first attribute in scalar context.</p>
<p>The attributes that can be retrieved are all the ones that can be set, and:</p>
<dl> 
<dt>width, height</dt> 
<dd>The width (height) of the string in pixels</dd> 
<dt>space</dt> 
<dd>The width of a space in pixels</dd> 
<dt>char_up, char_down</dt> 
<dd>The number of pixels that a character can stick out above and below the baseline. Note that this is only useful for TrueType fonts. For builtins char_up is equal to height, and char_down is always 0.</dd>
</dl>
<p>Note that some of these parameters (char_up, char_down and space) are generic font properties, and not necessarily a property of the text that is set.</p> <h3>$gd_text-&gt;width('string')</h3>
<p>Return the length of a string in pixels, without changing the current value of the text. Returns the width of 'string' rendered in the current font and size. On failure, returns undef.</p>
<p>The use of this method is vaguely deprecated.</p> <h3>$gd_text-&gt;is_builtin</h3>
<p>Returns true if the current object is based on a builtin GD font.</p> <h3>$gd_text-&gt;is_ttf</h3>
<p>Returns true if the current object is based on a TrueType font.</p> <h3>$gd_text-&gt;<b>can_do_ttf()</b> or GD::Text-&gt;<b>can_do_ttf()</b></h3>
<p>Return true if this object can handle TTF fonts.</p>
<p>This depends on whether your version of GD is newer than 1.19 and has TTF support compiled into it.</p> <h3>$gd_text-&gt;font_path(path_spec), GD::Text-&gt;font_path(path_spec)</h3>
<p>This sets the font path for the <i>class</i> (i.e. not just for the object). The &quot;set_font&quot; method will search this path to find the font specified if it is a TrueType font. It should contain a list of paths. The current directory is always searched first, unless '.' is present in FONT_PATH. Examples:</p>

<pre>  GD::Text-&gt;font_path('/usr/ttfonts'); # Unix
  GD::Text-&gt;font_path('c:/fonts');     # MS-OS
</pre>
<p>Any font name that is not an absolute path will first be looked for in the current directory, and then in /usr/ttfonts (c:\fonts).</p>

<pre>  GD::Text-&gt;font_path('/usr/ttfonts:.:lib/fonts'); # Unix
  GD::Text-&gt;font_path('c:/fonts;.;f:/fonts');      # MS-OS
</pre>
<p>Any font name that is not an absolute path will first be looked for in /usr/ttfonts (c:\fonts), then in the current directory. and then in lib/fonts (f:\fonts), relative to the current directory.</p>

<pre>  GD::Text-&gt;font_path(undef);
</pre>
<p>Font files are only looked for in the current directory.</p>
<p>FONT_PATH is initialised at module load time from the environment variables FONT_PATH or, if that's not present, TTF_FONT_PATH, or TT_FONT_PATH.</p>
<p>Returns the value the font path is set to. If called without arguments &quot;font_path&quot; returns the current font path.</p>
<p>Note: This currently only works for unices, and (hopefully) for Microsoft based OS's. If anyone feels the urge to have a look at the code, and send me patches for their OS, I'd be most grateful)</p> <h2>BUGS</h2>
<p>This module has only been tested with anglo-centric 'normal' fonts and encodings. Fonts that have other characteristics may not work well. If that happens, please let me know how to make this work better.</p>
<p>The font height gets estimated by building a string with all printable characters (with an ordinal value between 0 and 255) that pass the <b>POSIX::isprint()</b> test (and not the <b>isspace()</b> test). If your system doesn't have POSIX, I make an approximation that may be false. Under Perl 5.8.0 the [[:print:]] character class is used, since the POSIX is*() functions don't seem to work correctly.</p>
<p>The whole font path thing works well on Unix, but probably not very well on other OS's. This is only a problem if you try to use a font path. If you don't use a font path, there should never be a problem. I will try to expand this in the future, but only if there's a demand for it. Suggestions welcome.</p> <h2>COPYRIGHT</h2>
<p>copyright 1999 Martien Verbruggen (mgjv@comdyn.com.au)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gd/">GD</a></b>(3), <b>GD::Text::Wrap</b>(3), <b>GD::Text::Align</b>(3)</p>
