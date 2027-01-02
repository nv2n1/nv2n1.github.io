---
title: "Imager::Inline(3)"
name: "imager-inline"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-inline/"
description: "Imager::Inline – using Imager with Inline::C."
---

<p>Imager::Inline – using Imager with Inline::C.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Inline with =&gt; 'Imager';
  use Inline C =&gt; &lt;&lt;'EOS';
  Imager some_func(Imager::Color c, Imager::Fill f) {
    Imager img = i_img_8_new(200, 200, 3);
    /* fill with color */
    i_box_filled(img, 0, 0, 199, 199, c);
    /* inner area with fill */
    i_box_cfill(img, 50, 50, 149, 149, f);
    return img;
  }
  EOS</code></pre><h2>DESCRIPTION</h2>
<p>Imager hooks into Inline's &quot;with&quot; syntax to make it easier to write Inline::C code that works with Imager, you can call Imager functions without having to include headers or perform initialization.</p>
<p>Imager's Inline &quot;with&quot; support does the following:</p>
<ul> <li>add the installed Imager include directory to INC</li> <li>add the Imager typemap to TYPEMAPS</li> <li>include the headers needed by Imager C extension modules.</li> <li>declare and initialize the Imager API function table pointer</li> <li>filter the supplied code to replace Imager's class names with those that Inline::C can handle.</li>
</ul> <h2>LIMITATIONS</h2>
<p>The filtering mechanism is global, it will replace the class names even inside string constants. If you need a string matching the name of one of Imager's classes, like &quot;Imager::Color&quot; you will need to split it into 2 to use C's string pasting mechanism, for example: &quot;Imager:&quot; &quot;:Color&quot;.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>REVISION</h2>
<p>$Revision$</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::ExtUtils, Imager::API, Imager::APIRef, samples/inline_replace_color.pl</p>
