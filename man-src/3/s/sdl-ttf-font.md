---
title: "SDL::TTF::Font(3)"
name: "sdl-ttf-font"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-ttf-font/"
description: "SDL::TTF::Font – Font object type for SDL_ttf"
---

<p>SDL::TTF::Font – Font object type for SDL_ttf</p> <h2>CATEGORY</h2>
<p>TTF, Structure</p>  <h2>CONSTRUCTOR</h2>
<pre> my $font = SDL::TTF::Font-&gt;new($font_file, $point_size);
 
 my $font = SDL::TTF::Font-&gt;new($font_file, $point_size, $face_index);
</pre>
<p>Load file for use as a font, at the given size. This can load TTF, OTF and FON files. You can specify the face index of a font file containing multiple faces.</p>
<p>Returns: a SDL::TTF::Font object. &quot;undef&quot; is returned on errors.</p>
<p>Example:</p>

<pre> use SDL::TTF::Font;
 
 my $font = SDL::TTF::Font-&gt;new('arial.ttf', 24);
</pre> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>SEE ALSO</h2>
<p>SDL::TTF</p>
