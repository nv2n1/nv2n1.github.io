---
title: "Math::Complex(3)"
name: "math-complex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-complex/"
description: "Math::Complex – complex numbers and associated mathematical functions"
---

<p>Math::Complex – complex numbers and associated mathematical functions</p> <h2>SYNOPSIS</h2>
<pre><code>        use Math::Complex;
        $z = Math::Complex-&gt;make(5, 6);
        $t = 4 - 3*i + $z;
        $j = cplxe(1, 2*pi/3);</code></pre><h2>DESCRIPTION</h2>
<p>This package lets you create and manipulate complex numbers. By default, <i>Perl</i> limits itself to real numbers, but an extra &quot;use&quot; statement brings full complex support, along with a full set of mathematical functions typically associated with and/or extended to complex numbers.</p>
<p>If you wonder what complex numbers are, they were invented to be able to solve the following equation:</p>

<pre>        x*x = -1
</pre>
<p>and by definition, the solution is noted <i>i</i> (engineers use <i>j</i> instead since <i>i</i> usually denotes an intensity, but the name does not matter). The number <i>i</i> is a pure <i>imaginary</i> number.</p>
<p>The arithmetics with pure imaginary numbers works just like you would expect it with real numbers... you just have to remember that</p>

<pre>        i*i = -1
</pre>
<p>so you have:</p>

<pre>        5i + 7i = i * (5 + 7) = 12i
        4i - 3i = i * (4 - 3) = i
        4i * 2i = -8
        6i / 2i = 3
        1 / i = -i
</pre>
<p>Complex numbers are numbers that have both a real part and an imaginary part, and are usually noted:</p>

<pre>        a + bi
</pre>
<p>where &quot;a&quot; is the <i>real</i> part and &quot;b&quot; is the <i>imaginary</i> part. The arithmetic with complex numbers is straightforward. You have to keep track of the real and the imaginary parts, but otherwise the rules used for real numbers just apply:</p>

<pre>        (4 + 3i) + (5 - 2i) = (4 + 5) + i(3 - 2) = 9 + i
        (2 + i) * (4 - i) = 2*4 + 4i -2i -i*i = 8 + 2i + 1 = 9 + 2i
</pre>
<p>A graphical representation of complex numbers is possible in a plane (also called the <i>complex plane</i>, but it's really a 2D plane). The number</p>

<pre>        z = a + bi
</pre>
<p>is the point whose coordinates are (a, b). Actually, it would be the vector originating from (0, 0) to (a, b). It follows that the addition of two complex numbers is a vectorial addition.</p>
<p>Since there is a bijection between a point in the 2D plane and a complex number (i.e. the mapping is unique and reciprocal), a complex number can also be uniquely identified with polar coordinates:</p>

<pre>        [rho, theta]
</pre>
<p>where &quot;rho&quot; is the distance to the origin, and &quot;theta&quot; the angle between the vector and the <i>x</i> axis. There is a notation for this using the exponential form, which is:</p>

<pre>        rho * exp(i * theta)
</pre>
<p>where <i>i</i> is the famous imaginary number introduced above. Conversion between this form and the cartesian form &quot;a + bi&quot; is immediate:</p>

<pre>        a = rho * cos(theta)
        b = rho * sin(theta)
</pre>
<p>which is also expressed by this formula:</p>

<pre>        z = rho * exp(i * theta) = rho * (cos theta + i * sin theta)
</pre>
<p>In other words, it's the projection of the vector onto the <i>x</i> and <i>y</i> axes. Mathematicians call <i>rho</i> the <i>norm</i> or <i>modulus</i> and <i>theta</i> the <i>argument</i> of the complex number. The <i>norm</i> of &quot;z&quot; is marked here as abs(z).</p>
<p>The polar notation (also known as the trigonometric representation) is much more handy for performing multiplications and divisions of complex numbers, whilst the cartesian notation is better suited for additions and subtractions. Real numbers are on the <i>x</i> axis, and therefore <i>y</i> or <i>theta</i> is zero or <i>pi</i>.</p>
<p>All the common operations that can be performed on a real number have been defined to work on complex numbers as well, and are merely <i>extensions</i> of the operations defined on real numbers. This means they keep their natural meaning when there is no imaginary part, provided the number is within their definition set.</p>
<p>For instance, the &quot;sqrt&quot; routine which computes the square root of its argument is only defined for non-negative real numbers and yields a non-negative real number (it is an application from <b>R+</b> to <b>R+</b>). If we allow it to return a complex number, then it can be extended to negative real numbers to become an application from <b>R</b> to <b>C</b> (the set of complex numbers):</p>

<pre>        sqrt(x) = x &gt;= 0 ? sqrt(x) : sqrt(-x)*i
</pre>
<p>It can also be extended to be an application from <b>C</b> to <b>C</b>, whilst its restriction to <b>R</b> behaves as defined above by using the following definition:</p>

<pre>        sqrt(z = [r,t]) = sqrt(r) * exp(i * t/2)
</pre>
<p>Indeed, a negative real number can be noted &quot;[x,pi]&quot; (the modulus <i>x</i> is always non-negative, so &quot;[x,pi]&quot; is really &quot;-x&quot;, a negative number) and the above definition states that</p>

<pre>        sqrt([x,pi]) = sqrt(x) * exp(i*pi/2) = [sqrt(x),pi/2] = sqrt(x)*i
</pre>
<p>which is exactly what we had defined for negative real numbers above. The &quot;sqrt&quot; returns only one of the solutions: if you want the both, use the &quot;root&quot; function.</p>
<p>All the common mathematical functions defined on real numbers that are extended to complex numbers share that same property of working <i>as usual</i> when the imaginary part is zero (otherwise, it would not be called an extension, would it?).</p>
<p>A <i>new</i> operation possible on a complex number that is the identity for real numbers is called the <i>conjugate</i>, and is noted with a horizontal bar above the number, or &quot;~z&quot; here.</p>

<pre>         z = a + bi
        ~z = a - bi
</pre>
<p>Simple... Now look:</p>

<pre>        z * ~z = (a + bi) * (a - bi) = a*a + b*b
</pre>
<p>We saw that the norm of &quot;z&quot; was noted abs(z) and was defined as the distance to the origin, also known as:</p>

<pre>        rho = abs(z) = sqrt(a*a + b*b)
</pre>
<p>so</p>

<pre>        z * ~z = abs(z) ** 2
</pre>
<p>If z is a pure real number (i.e. &quot;b == 0&quot;), then the above yields:</p>

<pre>        a * a = abs(a) ** 2
</pre>
<p>which is true (&quot;abs&quot; has the regular meaning for real number, i.e. stands for the absolute value). This example explains why the norm of &quot;z&quot; is noted abs(z): it extends the &quot;abs&quot; function to complex numbers, yet is the regular &quot;abs&quot; we know when the complex number actually has no imaginary part... This justifies <i>a posteriori</i> our use of the &quot;abs&quot; notation for the norm.</p> <h2>OPERATIONS</h2>
<p>Given the following notations:</p>

<pre>        z1 = a + bi = r1 * exp(i * t1)
        z2 = c + di = r2 * exp(i * t2)
        z = &lt;any complex or real number&gt;
</pre>
<p>the following (overloaded) operations are supported on complex numbers:</p>

<pre>        z1 + z2 = (a + c) + i(b + d)
        z1 - z2 = (a - c) + i(b - d)
        z1 * z2 = (r1 * r2) * exp(i * (t1 + t2))
        z1 / z2 = (r1 / r2) * exp(i * (t1 - t2))
        z1 ** z2 = exp(z2 * log z1)
        ~z = a - bi
        abs(z) = r1 = sqrt(a*a + b*b)
        sqrt(z) = sqrt(r1) * exp(i * t/2)
        exp(z) = exp(a) * exp(i * b)
        log(z) = log(r1) + i*t
        sin(z) = 1/2i (exp(i * z1) - exp(-i * z))
        cos(z) = 1/2 (exp(i * z1) + exp(-i * z))
        atan2(y, x) = atan(y / x) # Minding the right quadrant, note the order.
</pre>
<p>The definition used for complex arguments of <b>atan2()</b> is</p>

<pre>       -i log((x + iy)/sqrt(x*x+y*y))
</pre>
<p>Note that atan2(0, 0) is not well-defined.</p>
<p>The following extra operations are supported on both real and complex numbers:</p>

<pre>        Re(z) = a
        Im(z) = b
        arg(z) = t
        abs(z) = r
        cbrt(z) = z ** (1/3)
        log10(z) = log(z) / log(10)
        logn(z, n) = log(z) / log(n)
        tan(z) = sin(z) / cos(z)
        csc(z) = 1 / sin(z)
        sec(z) = 1 / cos(z)
        cot(z) = 1 / tan(z)
        asin(z) = -i * log(i*z + sqrt(1-z*z))
        acos(z) = -i * log(z + i*sqrt(1-z*z))
        atan(z) = i/2 * log((i+z) / (i-z))
        acsc(z) = asin(1 / z)
        asec(z) = acos(1 / z)
        acot(z) = atan(1 / z) = -i/2 * log((i+z) / (z-i))
        sinh(z) = 1/2 (exp(z) - exp(-z))
        cosh(z) = 1/2 (exp(z) + exp(-z))
        tanh(z) = sinh(z) / cosh(z) = (exp(z) - exp(-z)) / (exp(z) + exp(-z))
        csch(z) = 1 / sinh(z)
        sech(z) = 1 / cosh(z)
        coth(z) = 1 / tanh(z)
        asinh(z) = log(z + sqrt(z*z+1))
        acosh(z) = log(z + sqrt(z*z-1))
        atanh(z) = 1/2 * log((1+z) / (1-z))
        acsch(z) = asinh(1 / z)
        asech(z) = acosh(1 / z)
        acoth(z) = atanh(1 / z) = 1/2 * log((1+z) / (z-1))
</pre>
<p><i>arg</i>, <i>abs</i>, <i>log</i>, <i>csc</i>, <i>cot</i>, <i>acsc</i>, <i>acot</i>, <i>csch</i>, <i>coth</i>, <i>acosech</i>, <i>acotanh</i>, have aliases <i>rho</i>, <i>theta</i>, <i>ln</i>, <i>cosec</i>, <i>cotan</i>, <i>acosec</i>, <i>acotan</i>, <i>cosech</i>, <i>cotanh</i>, <i>acosech</i>, <i>acotanh</i>, respectively. &quot;Re&quot;, &quot;Im&quot;, &quot;arg&quot;, &quot;abs&quot;, &quot;rho&quot;, and &quot;theta&quot; can be used also as mutators. The &quot;cbrt&quot; returns only one of the solutions: if you want all three, use the &quot;root&quot; function.</p>
<p>The <i>root</i> function is available to compute all the <i>n</i> roots of some complex, where <i>n</i> is a strictly positive integer. There are exactly <i>n</i> such roots, returned as a list. Getting the number mathematicians call &quot;j&quot; such that:</p>

<pre>        1 + j + j*j = 0;
</pre>
<p>is a simple matter of writing:</p>

<pre>        $j = (root(1, 3))[1];
</pre>
<p>The <i>k</i>th root for &quot;z = [r,t]&quot; is given by:</p>

<pre>        (root(z, n))[k] = r**(1/n) * exp(i * (t + 2*k*pi)/n)
</pre>
<p>You can return the <i>k</i>th root directly by &quot;root(z, n, k)&quot;, indexing starting from <i>zero</i> and ending at <i>n - 1</i>.</p>
<p>The <i>spaceship</i> numeric comparison operator, &lt;=&gt;, is also defined. In order to ensure its restriction to real numbers is conform to what you would expect, the comparison is run on the real part of the complex number first, and imaginary parts are compared only when the real parts match.</p> <h2>CREATION</h2>
<p>To create a complex number, use either:</p>

<pre>        $z = Math::Complex-&gt;make(3, 4);
        $z = cplx(3, 4);
</pre>
<p>if you know the cartesian form of the number, or</p>

<pre>        $z = 3 + 4*i;
</pre>
<p>if you like. To create a number using the polar form, use either:</p>

<pre>        $z = Math::Complex-&gt;emake(5, pi/3);
        $x = cplxe(5, pi/3);
</pre>
<p>instead. The first argument is the modulus, the second is the angle (in radians, the full circle is 2*pi). (Mnemonic: &quot;e&quot; is used as a notation for complex numbers in the polar form).</p>
<p>It is possible to write:</p>

<pre>        $x = cplxe(-3, pi/4);
</pre>
<p>but that will be silently converted into &quot;[3,-3pi/4]&quot;, since the modulus must be non-negative (it represents the distance to the origin in the complex plane).</p>
<p>It is also possible to have a complex number as either argument of the &quot;make&quot;, &quot;emake&quot;, &quot;cplx&quot;, and &quot;cplxe&quot;: the appropriate component of the argument will be used.</p>

<pre>        $z1 = cplx(-2,  1);
        $z2 = cplx($z1, 4);
</pre>
<p>The &quot;new&quot;, &quot;make&quot;, &quot;emake&quot;, &quot;cplx&quot;, and &quot;cplxe&quot; will also understand a single (string) argument of the forms</p>

<pre>        2-3i
        -3i
        [2,3]
        [2,-3pi/4]
        [2]
</pre>
<p>in which case the appropriate cartesian and exponential components will be parsed from the string and used to create new complex numbers. The imaginary component and the theta, respectively, will default to zero.</p>
<p>The &quot;new&quot;, &quot;make&quot;, &quot;emake&quot;, &quot;cplx&quot;, and &quot;cplxe&quot; will also understand the case of no arguments: this means plain zero or (0, 0).</p> <h2>DISPLAYING</h2>
<p>When printed, a complex number is usually shown under its cartesian style <i>a+bi</i>, but there are legitimate cases where the polar style <i>[r,t]</i> is more appropriate. The process of converting the complex number into a string that can be displayed is known as <i>stringification</i>.</p>
<p>By calling the class method &quot;Math::Complex::display_format&quot; and supplying either &quot;polar&quot; or &quot;cartesian&quot; as an argument, you override the default display style, which is &quot;cartesian&quot;. Not supplying any argument returns the current settings.</p>
<p>This default can be overridden on a per-number basis by calling the &quot;display_format&quot; method instead. As before, not supplying any argument returns the current display style for this number. Otherwise whatever you specify will be the new display style for <i>this</i> particular number.</p>
<p>For instance:</p>

<pre>        use Math::Complex;
        Math::Complex::display_format('polar');
        $j = (root(1, 3))[1];
        print &quot;j = $j\n&quot;;               # Prints &quot;j = [1,2pi/3]&quot;
        $j-&gt;display_format('cartesian');
        print &quot;j = $j\n&quot;;               # Prints &quot;j = -0.5+0.866025403784439i&quot;
</pre>
<p>The polar style attempts to emphasize arguments like <i>k*pi/n</i> (where <i>n</i> is a positive integer and <i>k</i> an integer within [-9, +9]), this is called <i>polar pretty-printing</i>.</p>
<p>For the reverse of stringifying, see the &quot;make&quot; and &quot;emake&quot;.</p> <h3>CHANGED IN PERL 5.6</h3>
<p>The &quot;display_format&quot; class method and the corresponding &quot;display_format&quot; object method can now be called using a parameter hash instead of just a one parameter.</p>
<p>The old display format style, which can have values &quot;cartesian&quot; or &quot;polar&quot;, can be changed using the &quot;style&quot; parameter.</p>

<pre>        $j-&gt;display_format(style =&gt; &quot;polar&quot;);
</pre>
<p>The one parameter calling convention also still works.</p>

<pre>        $j-&gt;display_format(&quot;polar&quot;);
</pre>
<p>There are two new display parameters.</p>
<p>The first one is &quot;format&quot;, which is a <b>sprintf()</b>-style format string to be used for both numeric parts of the complex number(s). The is somewhat system-dependent but most often it corresponds to &quot;%.15g&quot;. You can revert to the default by setting the &quot;format&quot; to &quot;undef&quot;.</p>

<pre>        # the $j from the above example
        $j-&gt;display_format('format' =&gt; '%.5f');
        print &quot;j = $j\n&quot;;               # Prints &quot;j = -0.50000+0.86603i&quot;
        $j-&gt;display_format('format' =&gt; undef);
        print &quot;j = $j\n&quot;;               # Prints &quot;j = -0.5+0.86603i&quot;
</pre>
<p>Notice that this affects also the return values of the &quot;display_format&quot; methods: in list context the whole parameter hash will be returned, as opposed to only the style parameter value. This is a potential incompatibility with earlier versions if you have been calling the &quot;display_format&quot; method in list context.</p>
<p>The second new display parameter is &quot;polar_pretty_print&quot;, which can be set to true or false, the default being true. See the previous section for what this means.</p> <h2>USAGE</h2>
<p>Thanks to overloading, the handling of arithmetics with complex numbers is simple and almost transparent.</p>
<p>Here are some examples:</p>

<pre>        use Math::Complex;
        $j = cplxe(1, 2*pi/3);  # $j ** 3 == 1
        print &quot;j = $j, j**3 = &quot;, $j ** 3, &quot;\n&quot;;
        print &quot;1 + j + j**2 = &quot;, 1 + $j + $j**2, &quot;\n&quot;;
        $z = -16 + 0*i;                 # Force it to be a complex
        print &quot;sqrt($z) = &quot;, sqrt($z), &quot;\n&quot;;
        $k = exp(i * 2*pi/3);
        print &quot;$j - $k = &quot;, $j - $k, &quot;\n&quot;;
        $z-&gt;Re(3);                      # Re, Im, arg, abs,
        $j-&gt;arg(2);                     # (the last two aka rho, theta)
                                        # can be used also as mutators.
</pre> <h2>CONSTANTS</h2> <h3>PI</h3>
<p>The constant &quot;pi&quot; and some handy multiples of it (pi2, pi4, and pip2 (pi/2) and pip4 (pi/4)) are also available if separately exported:</p>

<pre>    use Math::Complex ':pi'; 
    $third_of_circle = pi2 / 3;
</pre> <h3>Inf</h3>
<p>The floating point infinity can be exported as a subroutine <b>Inf()</b>:</p>

<pre>    use Math::Complex qw(Inf sinh);
    my $AlsoInf = Inf() + 42;
    my $AnotherInf = sinh(1e42);
    print &quot;$AlsoInf is $AnotherInf\n&quot; if $AlsoInf == $AnotherInf;
</pre>
<p>Note that the stringified form of infinity varies between platforms: it can be for example any of</p>

<pre>   inf
   infinity
   INF
   1.#INF
</pre>
<p>or it can be something else.</p>
<p>Also note that in some platforms trying to use the infinity in arithmetic operations may result in Perl crashing because using an infinity causes SIGFPE or its moral equivalent to be sent. The way to ignore this is</p>

<pre>  local $SIG{FPE} = sub { };
</pre> <h2>ERRORS DUE TO DIVISION BY ZERO OR LOGARITHM OF ZERO</h2>
<p>The division (/) and the following functions</p>

<pre>        log     ln      log10   logn
        tan     sec     csc     cot
        atan    asec    acsc    acot
        tanh    sech    csch    coth
        atanh   asech   acsch   acoth
</pre>
<p>cannot be computed for all arguments because that would mean dividing by zero or taking logarithm of zero. These situations cause fatal runtime errors looking like this</p>

<pre>        cot(0): Division by zero.
        (Because in the definition of cot(0), the divisor sin(0) is 0)
        Died at ...
</pre>
<p>or</p>

<pre>        atanh(-1): Logarithm of zero.
        Died at...
</pre>
<p>For the &quot;csc&quot;, &quot;cot&quot;, &quot;asec&quot;, &quot;acsc&quot;, &quot;acot&quot;, &quot;csch&quot;, &quot;coth&quot;, &quot;asech&quot;, &quot;acsch&quot;, the argument cannot be 0 (zero). For the logarithmic functions and the &quot;atanh&quot;, &quot;acoth&quot;, the argument cannot be 1 (one). For the &quot;atanh&quot;, &quot;acoth&quot;, the argument cannot be -1 (minus one). For the &quot;atan&quot;, &quot;acot&quot;, the argument cannot be &quot;i&quot; (the imaginary unit). For the &quot;atan&quot;, &quot;acoth&quot;, the argument cannot be &quot;-i&quot; (the negative imaginary unit). For the &quot;tan&quot;, &quot;sec&quot;, &quot;tanh&quot;, the argument cannot be <i>pi/2 + k * pi</i>, where <i>k</i> is any integer. atan2(0, 0) is undefined, and if the complex arguments are used for <b>atan2()</b>, a division by zero will happen if z1**2+z2**2 == 0.</p>
<p>Note that because we are operating on approximations of real numbers, these errors can happen when merely `too close' to the singularities listed above.</p> <h2>ERRORS DUE TO INDIGESTIBLE ARGUMENTS</h2>
<p>The &quot;make&quot; and &quot;emake&quot; accept both real and complex arguments. When they cannot recognize the arguments they will die with error messages like the following</p>

<pre>    Math::Complex::make: Cannot take real part of ...
    Math::Complex::make: Cannot take real part of ...
    Math::Complex::emake: Cannot take rho of ...
    Math::Complex::emake: Cannot take theta of ...
</pre> <h2>BUGS</h2>
<p>Saying &quot;use Math::Complex;&quot; exports many mathematical routines in the caller environment and even overrides some (&quot;sqrt&quot;, &quot;log&quot;, &quot;atan2&quot;). This is construed as a feature by the Authors, actually... ;-)</p>
<p>All routines expect to be given real or complex numbers. Don't attempt to use BigFloat, since Perl has currently no rule to disambiguate a '+' operation (for instance) between two overloaded entities.</p>
<p>In Cray UNICOS there is some strange numerical instability that results in <b>root()</b>, <b>cos()</b>, <b>sin()</b>, <b>cosh()</b>, <b>sinh()</b>, losing accuracy fast. Beware. The bug may be in UNICOS math libs, in UNICOS C compiler, in Math::Complex. Whatever it is, it does not manifest itself anywhere else where Perl runs.</p> <h2>SEE ALSO</h2>
<p>Math::Trig</p> <h2>AUTHORS</h2>
<p>Daniel S. Lewart &lt;<i>lewart!at!uiuc.edu</i>&gt;, Jarkko Hietaniemi &lt;<i>jhi!at!iki.fi</i>&gt;, Raphael Manfredi &lt;<i>Raphael_Manfredi!at!pobox.com</i>&gt;, Zefram &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
