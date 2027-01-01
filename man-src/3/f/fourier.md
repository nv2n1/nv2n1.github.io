---
title: "fourier(3)"
name: "fourier"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fourier/"
description: "math::fourier – Discrete and fast fourier transforms"
---

<p>math::fourier – Discrete and fast fourier transforms</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require math::fourier 1.0.3</p><p>::math::fourier::dft in_data</p><p>::math::fourier::inverse_dft in_data</p><p>::math::fourier::lowpass cutoff in_data</p><p>::math::fourier::highpass cutoff in_data</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>math::fourier</b> package uses the fast Fourier transform, if applicable, or the ordinary transform to implement the discrete Fourier transform. It also provides a few simple filter procedures as an illustration of how such filters can be implemented.</p>
<p>The purpose of this document is to describe the implemented procedures and provide some examples of their usage. As there is ample literature on the algorithms involved, we refer to relevant text books for more explanations. We also refer to the original Wiki page on the subject which describes some of the considerations behind the current implementation.</p> <h2>GENERAL INFORMATION</h2>
<p>The two top-level procedures defined are</p>
<ul> <li>dft data-list</li> <li>inverse_dft data-list</li>
</ul>
<p>Both take a list of <i>complex numbers</i> and apply a Discrete Fourier Transform (DFT) or its inverse respectively to these lists of numbers. A &quot;complex number&quot; in this case is either (i) a pair (two element list) of numbers, interpreted as the real and imaginary parts of the complex number, or (ii) a single number, interpreted as the real part of a complex number whose imaginary part is zero. The return value is always in the first format. (The DFT generally produces complex results even if the input is purely real.) Applying first one and then the other of these procedures to a list of complex numbers will (modulo rounding errors due to floating point arithmetic) return the original list of numbers.</p>
<p>If the input length N is a power of two then these procedures will utilize the O(N log N) Fast Fourier Transform algorithm. If input length is not a power of two then the DFT will instead be computed using the naive quadratic algorithm.</p>
<p>Some examples:</p> <pre>    % dft {1 2 3 4}
    {10 0.0} {-2.0 2.0} {-2 0.0} {-2.0 -2.0}
    % inverse_dft {{10 0.0} {-2.0 2.0} {-2 0.0} {-2.0 -2.0}}
    {1.0 0.0} {2.0 0.0} {3.0 0.0} {4.0 0.0}
    % dft {1 2 3 4 5}
    {15.0 0.0} {-2.5 3.44095480118} {-2.5 0.812299240582} {-2.5 -0.812299240582} {-2.5 -3.44095480118}
    % inverse_dft {{15.0 0.0} {-2.5 3.44095480118} {-2.5 0.812299240582} {-2.5 -0.812299240582} {-2.5 -3.44095480118}}
    {1.0 0.0} {2.0 8.881784197e-17} {3.0 4.4408920985e-17} {4.0 4.4408920985e-17} {5.0 -8.881784197e-17}
</pre> <p>In the last case, the imaginary parts &lt;1e-16 would have been zero in exact arithmetic, but aren't here due to rounding errors.</p>
<p>Internally, the procedures use a flat list format where every even index element of a list is a real part and every odd index element is an imaginary part. This is reflected in the variable names by Re_ and Im_ prefixes.</p>
<p>The package includes two simple filters. They have an analogue equivalent in a simple electronic circuit, a resistor and a capacitance in series. Using these filters requires the <b>math::complexnumbers</b> package.</p> <h2>PROCEDURES</h2>
<p>The public Fourier transform procedures are:</p>
<dl> 
<dt><b>::math::fourier::dft</b> <i>in_data</i></dt> 
<dd>Determine the <i>Fourier transform</i> of the given list of complex numbers. The result is a list of complex numbers representing the (complex) amplitudes of the Fourier components.</dd>
</dl> <dl> 
<dt>list <i>in_data</i></dt> 
<dd>List of data</dd>
</dl> 
<dl> 
<dt><b>::math::fourier::inverse_dft</b> <i>in_data</i></dt> 
<dd>Determine the <i>inverse Fourier transform</i> of the given list of complex numbers (interpreted as amplitudes). The result is a list of complex numbers representing the original (complex) data</dd>
</dl> <dl> 
<dt>list <i>in_data</i></dt> 
<dd>List of data (amplitudes)</dd>
</dl> 
<dl> 
<dt><b>::math::fourier::lowpass</b> <i>cutoff</i> <i>in_data</i></dt> 
<dd>Filter the (complex) amplitudes so that high-frequency components are suppressed. The implemented filter is a first-order low-pass filter, the discrete equivalent of a simple electronic circuit with a resistor and a capacitance.</dd>
</dl> <dl> 
<dt>float <i>cutoff</i></dt> 
<dd>Cut-off frequency</dd> 
<dt>list <i>in_data</i></dt> 
<dd>List of data (amplitudes)</dd>
</dl> 
<dl> 
<dt><b>::math::fourier::highpass</b> <i>cutoff</i> <i>in_data</i></dt> 
<dd>Filter the (complex) amplitudes so that low-frequency components are suppressed. The implemented filter is a first-order low-pass filter, the discrete equivalent of a simple electronic circuit with a resistor and a capacitance.</dd>
</dl> <dl> 
<dt>float <i>cutoff</i></dt> 
<dd>Cut-off frequency</dd> 
<dt>list <i>in_data</i></dt> 
<dd>List of data (amplitudes)</dd>
</dl>  <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: fourier</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>FFT, Fourier transform, complex numbers, mathematics</p> <h2>CATEGORY</h2>
<p>Mathematics</p>
