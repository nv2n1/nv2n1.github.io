---

title: "gamma4scanimage(1)"
name: "gamma4scanimage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gamma4scanimage/"
description: "gamma4scanimage – create a gamma table for scanimage"
---

<p>gamma4scanimage – create a gamma table for scanimage</p> <h2>SYNOPSIS</h2>
<pre><code>gamma4scanimage gamma [shadow
    [highlight [maxin [maxout]]]]</code></pre><h2>DESCRIPTION</h2>
<p>The tool <b>gamma4scanimage</b> creates a gamma table in the format expected by scanimage. You can define a <b>gamma,</b> a <b>shadow</b> and a <b>highlight</b> value. You also can specify the size (<b>maxin</b>) and maximum output value (<b>maxout</b>) of the gamma table.</p>
<p><b>gamma</b> is a floating point value, neutral value being 1.0. If the value is larger than 1.0 then the image is brighter.</p>
<p><b>shadow</b> defines the minimum input value that is necessary to create an output value larger than zero. shadow has to be in the range [0..<b>maxin</b>]. Its default value is 0.</p>
<p><b>highlight</b> defines the maximum input value that produces an output value smaller than maxout. highlight must be in the range [0..<b>maxin</b>] and larger than shadow. Its default value is the same as <b>maxin</b> (16383 if not set).</p>
<p><b>maxin</b> defines the size of the gamma table. The size depends on the scanner/backend. If the scanner uses 8 bit gamma input then <b>maxin</b> must be set to 255, 1023 for 10 bits, 4095 for 12 bits, and 16383 for 14 bits. The default is 16383. To find out what value <b>maxin</b> has to be, call <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) with a very large gamma table [0]0-[99999]255 and <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) will print an error message with the needed gamma table size.</p>
<p><b>maxout</b> defines the maximum output value. Take a look at the output of <i>scanimage -h</i> to find out what <b>maxout</b> must be. The default value is 255.</p> <h2>EXAMPLE</h2>
<p>scanimage --custom-gamma=yes --gamma-table `gamma4scanimage 1.8 0 11500 16383 255` &gt;image.pnm</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Oliver Rauch</p>
 <h2>EMAIL-CONTACT</h2>
<p><i>Oliver.Rauch@Rauch-Domain.DE</i></p>
