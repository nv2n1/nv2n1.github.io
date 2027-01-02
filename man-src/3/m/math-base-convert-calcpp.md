---
title: "Math::Base::Convert::CalcPP(3)"
name: "math-base-convert-calcpp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-base-convert-calcpp/"
description: "Math::Base::Convert::CalcPP – standard methods used by Math::Base::Convert"
---

<p>Math::Base::Convert::CalcPP – standard methods used by Math::Base::Convert</p> <h2>DESCRIPTION</h2>
<p>This module contains the standard methods used by <b>Math::Base::Convert</b> to convert from one base number to another base number.</p>
<ul> <li>$carry = addbaseno($reg32ptr,$int) <p>This function adds an integer &lt; 65536 to a long n*32 bit register and returns the carry.</p> </li> <li>multiply($reg32ptr,$int) <p>This function multiplies a long n*32 bit register by an integer &lt; 65536</p> </li> <li>($qptr,$remainder) = dividebybase($reg32ptr,$int) <p>this function divides a long n*32 bit register by an integer &lt; 65536 and returns a pointer to a long n*32 bit quotient and an integer remainder.</p> </li> <li>$bc-&gt;useFROMbaseto32wide <p>This method converts FROM an input base string to a long n*32 bit register using an algorithim like:</p>  <pre>        $longnum = 0;
        for $char ( $in_str =~ /./g ) {
          $longnum *= $base;
          $longnum += $value{$char)
        }
        return $number;
    </pre> </li> <li>$output = $bc-&gt;use32wideTObase <p>This method converts a long n*32 bit register TO a base number using an algorithim like:</p>  <pre>    $output = '';
    while( $longnum &gt; 0 ) {
      $output = ( $longnum % $base ) . $output;
      $num = int( $longnum / $base );
    }
    return $output;
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Michael Robinton, michael@bizsystems.com</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-15, Michael Robinton</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
