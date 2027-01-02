---
title: "odfhighlight(1)"
name: "odfhighlight"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odfhighlight/"
description: "odfhighlight – search, replace and highlight text in a document"
---

<p>odfhighlight – search, replace and highlight text in a document</p> <h2>SYNOPSIS</h2>
<p>odfhighlight "source.odt" "search string" -r "replacement" -o "target.odt"</p><p>replaces "search string" by "replacement" in the file "source.odt", highlights each replacement with a yellow (default) backgound, then writes the resulting document as "target.odt"</p><p>odfhighlight "myfile.odt" "search string" -color "green"</p><p>highlights each occurrence of "search string" in "myfile.odt" with a green background color, without changing the text (without "-o" option, the changes apply to "myfile.odt"</p><h2>ARGUMENTS AND OPTIONS</h2> <h3>Default behaviour</h3>
<p>With the &quot;minimal&quot; command line, with only a filename and a string as arguments, each matching string is highlighted with a yellow background and represented with the &quot;Standard&quot; style.</p> <h3>Options</h3>
<pre>        -e --encoding &quot;xxxxxx&quot;
                character set to use, if different from the default
                
        -r --replacement &quot;new string&quot;
                &quot;new string&quot; is used as a replacement for &quot;search string&quot;
        -c --color &quot;code&quot;
                an RGB color code, expressed either as the concatenation of
                3 comma-separated decimal values (each one in the range
                0..255, ex: &quot;72,61,139&quot; for a dark slate blue), or a 6-digit
                hexadecimal number, preceded by a &quot;#&quot; (ex: #00ff00 for green)
                or, if a colormap is available and known in your
                OpenOffice::OODoc installation, a symbolic color name (ex:
                &quot;sky blue&quot;)
        -s --stylename &quot;name&quot;
                the name of the color style (default: &quot;MyHighlight&quot;); the
                user must provide a style name that is not already in use
                in the document
        -p --property &quot;property=value&quot;
                This option can be repeated; each occurrence gives an
                additional property for the highlight style (font name, size,
                foreground color, ...). For example, with the combination of
                -p 'fo:color=#ff0000' and -p 'fo:font-size=18pt', the
                highlighted text will be made of 18pt-sized, red characters.
                In order to master these options, you should have some
                knowledge of the Form Objects (FO) vocabulary that is used
                in the OpenDocument specification.
        
        -o --output &quot;filename&quot;
        -t --target &quot;filename&quot;
                an alternative filename to save the modified document, when
                the source document must remain unchanged
</pre>
