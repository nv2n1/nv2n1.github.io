---
title: "Text::Sass::Functions(3)"
name: "text-sass-functions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-sass-functions/"
description: "Text::Sass::Functions"
---

<p>Text::Sass::Functions</p> <h2>VERSION</h2>
<p>$LastChangedRevision: 71 $</p>   <h2>SUBROUTINES/METHODS</h2> <h3>rgb(red, green, blue)</h3>
<p>Converts triplet into a color.</p> <h3>red(color)</h3>
<p>Returns the red part of a color.</p> <h3>green(color)</h3>
<p>Returns the green part of a color.</p> <h3>blue(color)</h3>
<p>Returns the blue part og a color.</p> <h3>mix(color1, color2, weight = 50%)</h3>
<p>Mixes two colors together.</p> <h3>hsl(hue, saturation, lightness)</h3>
<p>Converts as hsl triplet into a color.</p> <h3>hue(color)</h3>
<p>Returns the hue part of a color.</p> <h3>saturation(color)</h3>
<p>Returns the saturation part of a color.</p> <h3>lightness(color)</h3>
<p>Returns the lightness part of a color.</p> <h3>adjust_hue(color)</h3>
<p>Changes the hue of a color, can be called as adjust-hue.</p> <h3>lighten(color, amount)</h3>
<p>Makes a color lighter.</p> <h3>darken(color, amount)</h3>
<p>Makes a color darker.</p> <h3>saturate(color, amount)</h3>
<p>Makes a color more saturated.</p> <h3>desaturate(color, amount)</h3>
<p>Makes a color less saturated.</p> <h3>grayscale(color)</h3>
<p>Converts a color to grayscale.</p> <h3>complement(color)</h3>
<p>Returns the complement of a color.</p> <h3>unquote(str)</h3>
<p>Removes the quotes from a string.</p> <h3>quote(str)</h3>
<p>Adds quotes to a string.</p> <h3>percentage(num)</h3>
<p>Converts a unitless number to a percentage.</p> <h3>round(num)</h3>
<p>Rounds a number to the nearest whole number.</p> <h3>ceil(num)</h3>
<p>Rounds a number up to the nearest whole number.</p> <h3>floor(num)</h3>
<p>Rounds a number down to the nearest whole number.</p> <h3>abs(num)</h3>
<p>Returns the absolute value of a number.</p> <h3>unit(num)</h3>
<p>Returns the unit of a value.</p> <h3>unitless(num)</h3>
<p>Returns true if the number has no unit.</p>   <h2>DEPENDENCIES</h2>
<dl> 
<dt>strict</dt> 
 
<dt>warnings</dt> 
 
<dt>Carp</dt> 
 
<dt>POSIX</dt> 
 
<dt>Readonly</dt> 
 
<dt>Convert::Color</dt> 
 
<dt>Text::Sass::Expr</dt> 

</dl>  <h2>BUGS AND LIMITATIONS</h2>
<p>Missing alpha routines rgba &amp; hsla methods.</p>
<p><b>mix()</b> doesn't support weight.</p> <h2>AUTHOR</h2>
<p>Author: Bjørn-Olav Strand</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.10 or, at your option, any later version of Perl 5 you may have available.</p>
