---
title: "Algorithm::CheckDigits(3)"
name: "algorithm-checkdigits"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-checkdigits/"
description: "Algorithm::CheckDigits – Perl extension to generate and test check digits"
---

<p>Algorithm::CheckDigits – Perl extension to generate and test check digits</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MAlgorithm::CheckDigits -e Algorithm::CheckDigits::print_methods</code></pre><p>or</p><pre><code>  use Algorithm::CheckDigits;
  
  @ml = Algorithm::CheckDigits-&gt;method_list();
  %md = Algorithm::CheckDigits-&gt;method_descriptions();
  $isbn = CheckDigits('ISBN');
  if ($isbn-&gt;is_valid('3-930673-48-7')) {
        # do something
  }
  $cn = $isbn-&gt;complete('3-930673-48');     # $cn = '3-930673-48-7'
  $cd = $isbn-&gt;checkdigit('3-930673-48-7'); # $cd = '7'
  $bn = $isbn-&gt;basenumber('3-930673-48-7'); # $bn = '3-930673-48'</code></pre><h2>ABSTRACT</h2>
<p>This module provides a number of methods to test and generate check digits. For more information have a look at the web site <i>www.pruefziffernberechnung.de</i> (german).</p> <h2>SUBROUTINES/METHODS</h2> <h3>CheckDigits($method)</h3>
<p>Returns an object of an appropriate Algorithm::CheckDigits class for the given algorithm.</p>
<p>Dies with an error message if called with an unknown algorithm.</p>
<p>See below for the available algorithms. Every object understands the following methods:</p>
<dl> 
<dt>is_valid($number)</dt> 
<dd>Returns true or false if $number contains/contains no valid check digit.</dd> 
<dt>complete($number)</dt> 
<dd>Returns a string representation of $number completed with the appropriate check digit.</dd> 
<dt>checkdigit($number)</dt> 
<dd>Extracts the check digit from $number if $number contains a valid check digit.</dd> 
<dt>basenumber($number)</dt> 
<dd>Extracts the basenumber from $number if $number contains a valid check digit.</dd>
</dl> <h3>Algorithm::CheckDigits::plug_in($module, $description, $prefkey)</h3>
<p>Register a module that provides the same four methods as above. This function returns a handle with which the registered module can be instantiated.</p>
<p>The first argument $module is the module to be used for this plugin. This argument is mandatory. Do not register 'Algorithm::CheckDigits'.</p>
<p>The second argument is a short description of the algorithm. If it is omitted, the string &quot;algorithm of module $module&quot; will be taken.</p>
<p>The third argument is the preferred key for this algorithm. The &quot;plug_in()&quot; function does not guarantee to register the algorithm with this key. Instead it returns the key under which the algorithm is registered.</p>
<p>See &quot;REGISTERING PLUGINS&quot; for more information on registering plugins.</p> <h3><b>Algorithm::CheckDigits::method_list()</b></h3>
<p>Returns a list of known methods for check digit computation.</p> <h3><b>Algorithm::CheckDigits::method_descriptions()</b></h3>
<p>Returns a hash of descriptions for the known methods for check digit computations. The keys of the hash are the values returned by &quot;method_list()&quot;.</p> <h3><b>Algorithm::CheckDigits::print_methods()</b></h3>
<p>Returns a list of known methods for check digit computation.</p>
<p>You may use the following to find out which methods your version of Algorithm::CheckDigits provides and where to look for further information.</p>

<pre> perl -MAlgorithm::CheckDigits -e Algorithm::CheckDigits::print_methods
</pre> <h3>CHECK SUM METHODS</h3>
<p>At the moment these methods to compute check digits are provided: (vatrn - VAT Return Number, in german ustid UmsatzSTeuer-ID)</p>
<dl> 
<dt>euronote</dt> 
<dd>European bank notes, see Algorithm::CheckDigits::M09_001.</dd> 
<dt>amex, bahncard, diners, discover, enroute, eurocard, happydigits, isin, jcb, klubkarstadt, mastercard, miles&amp;more, visa, imei, imeisv</dt> 
<dd>See Algorithm::CheckDigits::M10_001.</dd> 
<dt>siren, siret</dt> 
<dd>See Algorithm::CheckDigits::M10_002.</dd> 
<dt>ismn</dt> 
<dd>See Algorithm::CheckDigits::M10_003.</dd> 
<dt>ean, iln, isbn13, nve, 2aus5</dt> 
<dd>See Algorithm::CheckDigits::M10_004.</dd> 
<dt>identcode_dp, leitcode_dp</dt> 
<dd>See Algorithm::CheckDigits::M10_005.</dd> 
<dt>rentenversicherung</dt> 
<dd>See Algorithm::CheckDigits::M10_006.</dd> 
<dt>sedol</dt> 
<dd>See Algorithm::CheckDigits::M10_008.</dd> 
<dt>betriebsnummer</dt> 
<dd>See Algorithm::CheckDigits::M10_009.</dd> 
<dt>postscheckkonti</dt> 
<dd>See Algorithm::CheckDigits::M10_010.</dd> 
<dt>ups</dt> 
<dd>See Algorithm::CheckDigits::M10_011.</dd> 
<dt>hkid, isbn, issn, nhs_gb, ustid_pt, vat_sl, wagonnr_br</dt> 
<dd>See Algorithm::CheckDigits::M11_001.</dd> 
<dt>pzn</dt> 
<dd>See Algorithm::CheckDigits::M11_002.</dd> 
<dt>pkz</dt> 
<dd>See Algorithm::CheckDigits::M11_003.</dd> 
<dt>cpf, titulo_eleitor</dt> 
<dd>See Algorithm::CheckDigits::M11_004.</dd> 
<dt>ccc_es</dt> 
<dd>See Algorithm::CheckDigits::M11_006.</dd> 
<dt>ustid_fi, vatrn_fi</dt> 
<dd>See Algorithm::CheckDigits::M11_007.</dd> 
<dt>ustid_dk, vatrn_dk</dt> 
<dd>See Algorithm::CheckDigits::M11_008.</dd> 
<dt>nric_sg</dt> 
<dd>See Algorithm::CheckDigits::M11_009.</dd> 
<dt>ahv_ch</dt> 
<dd>See Algorithm::CheckDigits::M11_010.</dd> 
<dt>ustid_nl, vatrn_nl</dt> 
<dd>See Algorithm::CheckDigits::M11_011.</dd> 
<dt>bwpk_de</dt> 
<dd>See Algorithm::CheckDigits::M11_012.</dd> 
<dt>ustid_gr, vatrn_gr</dt> 
<dd>See Algorithm::CheckDigits::M11_013.</dd> 
<dt>esr5_ch</dt> 
<dd>See Algorithm::CheckDigits::M11_015.</dd> 
<dt>ustid_pl, vatrn_pl</dt> 
<dd>See Algorithm::CheckDigits::M11_016.</dd> 
<dt>ecno, ec-no, einecs, elincs</dt> 
<dd>See Algorithm::CheckDigits::M11_017.</dd> 
<dt>isan</dt> 
<dd>See Algorithm::CheckDigits::M16_001.</dd> 
<dt>dni_es</dt> 
<dd>See Algorithm::CheckDigits::M23_001.</dd> 
<dt>ustid_ie, vatrn_ie</dt> 
<dd>See Algorithm::CheckDigits::M23_002.</dd> 
<dt>code_39</dt> 
<dd>See Algorithm::CheckDigits::M43_001.</dd> 
<dt>ustid_lu, vatrn_lu</dt> 
<dd>See Algorithm::CheckDigits::M89_001.</dd> 
<dt>ustid_be, vatrn_be</dt> 
<dd>See Algorithm::CheckDigits::M97_001.</dd> 
<dt>iban</dt> 
<dd>See Algorithm::CheckDigits::M97_002.</dd> 
<dt>upc</dt> 
<dd>See Algorithm::CheckDigits::MBase_001.</dd> 
<dt>blutbeutel, bzue_de, ustid_de, vatrn_de</dt> 
<dd>See Algorithm::CheckDigits::MBase_002.</dd> 
<dt>sici</dt> 
<dd>See Algorithm::CheckDigits::MBase_003.</dd> 
<dt>pa_de</dt> 
<dd>See Algorithm::CheckDigits::MXX_001.</dd> 
<dt>cas</dt> 
<dd>See Algorithm::CheckDigits::MXX_002.</dd> 
<dt>dem</dt> 
<dd>Old german bank notes (DEM), see Algorithm::CheckDigits::MXX_003.</dd> 
<dt>ustid_at, vatrn_at</dt> 
<dd>See Algorithm::CheckDigits::MXX_004.</dd> 
<dt>esr9_ch</dt> 
<dd>See Algorithm::CheckDigits::MXX_005.</dd> 
<dt>verhoeff</dt> 
<dd>Verhoeff scheme, see Algorithm::CheckDigits::MXX_006 or Algorithm::Verhoeff</dd>
</dl> <h3>EXPORT</h3>
<p>This module exports the Function &quot;CheckDigits()&quot; that is used to create an instance of a checker with the given algorithm.</p> <h2>REGISTERING PLUGINS</h2>
<p>Brian T. Wightman was the first, asking me to add a plugin registry to Algorithm::CheckDigits and so I added the function &quot;plug_in()&quot; that does just this, registering plug in modules to be used just like the modules in the distribution of this module.</p>
<p>Providing some means to add additional algorithms without the need to change the module has the benefit that the user of those additional algorithms may easily use them with the same interface as the other algorithms without having to wait for a new version, that may or may not include the wanted algorithm.</p>
<p>But there is a problem: the user must be able to select the new algorithms like he did with the other ones. And the catch is: since these new algorithms are developed independently there is no guarantee that no more than one module applies for the same handle. I could have implemented some simple strategies like last one wins (the module that registers last for a given handle is the one that is choosen) or first one wins (the first registered module is choosen). Instead I went for something more complex to assure that every module that wants to get registered will be registered and that every registered module will be accessible by the same handle as long as the program runs. To make this work &quot;plug_in()&quot; sees the third argument only as a hint how the handle should look like, when a module is registered. It returns the real handle with which the algorithm can be instantiated. That means a developer of a plugin module cannot make the handle immediately available like I did for the modules in the distribution. Instead there should be something like a public variable or function that returns the handle as it came back from the &quot;plug_in()&quot; function.</p>
<p>This could go like this in the module:</p>

<pre> package Algorithm::XyZ;
 use Algorithm::CheckDigits;
 our $xyz = Algorithm::CheckDigits::plug_in('Algorithm::XyZ',
                                            'XyZ check digits',
                                            'xyz');
</pre>
<p>And the user of this algorithm would write something like this:</p>

<pre> use Algorithm::CheckDigits;
 use Algorithm::XyZ;
 my $cd = CheckDigits($Algorithm::XyZ::xyz);
 if ($cd-&gt;is_valid($some_number)) {
     # do something
 }
</pre>
<p>Please have a look at the plugin tests in the test directory (<i>t/plugin*.t</i>) and the accompanying modules (<i>t/PluginLib*.pm</i>) for example usage. You may also try to load an additional module with the scripts in <i>bin</i> and <i>cgi-bin</i> and look for the additional algorithms in the output:</p>

<pre> perl -Ilib -It -MPluginLibA bin/checkdigits.pl list
 perl -Ilib -It -MPluginLibA cgi-bin/checkdigits.cgi
</pre> <h3>Namespace</h3>
<p>I would like to ask you to use any namespace below or outside but not direct Algorithm::CheckDigits. That means for instance for the XyZ algorithm, Algorithm::XyZ would be fine, Algorithm::CheckDigits::Plugin::XyZ or Algorithm::CheckDigits::X::XyZ would be fine too. But Algorithm::CheckDigits::XyZ could collide with some future version of the Algorithm::CheckDigits distribution, so please avoid this namespace.</p> <h2>SEE ALSO</h2>
<p>perl, <i>www.pruefziffernberechnung.de</i>.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>The function &quot;plug_in()&quot; dies if you try to register the module 'Algorithm::CheckDigits'.</p>
<p>Please report any bugs or feature requests to &quot;bug-algorithm-checkdigits@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Mathias Weidner, &quot;mamawe@cpan.org&quot;</p> <h2>THANKS</h2>
<p>Petri Oksanen made me aware that CheckDigits('IMEI') would invoke no test at all since there was no entry for this in the methods hash.</p>
<p>Brian T. Wightman made me think about and implement the plugin interface.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004-2020 by Mathias Weidner</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
