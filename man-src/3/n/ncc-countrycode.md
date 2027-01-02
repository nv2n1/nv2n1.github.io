---
title: "NCC::CountryCode(3)"
name: "ncc-countrycode"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ncc-countrycode/"
description: "NCC::CountryCode – Perl extension for blah blah blah"
---

<p>NCC::CountryCode – Perl extension for blah blah blah</p> <h2>SYNOPSIS</h2>
<pre><code>  use NCC::CountryCode;
  
  my $cc = new NCC::CountryCode();
  
  my $cc_hash = $cc-&gt;getCCs();
  
  print ($cc-&gt;isCC('NL')) ? "exists" : "non-existing";
  
  $cc-&gt;CC2Country('fr');
  
  $cc-&gt;Country2CC('russia');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides class and several methods to simplify mapping between country names and country codes, as they assigned in the ISO3166.</p>
<p>The <b>CC2Country()</b> method maps country code to the corresponding country name or empty string, if it doesn\'t exist.</p>
<p>The <b>Country2CC()</b> tries to map passed country name into country code. As the spelling of the name may vary, this function tries to find all possible matches for passed name. In array context method returns hash of country codes and names, in scalar - a string, containing all possible country codes and corresponding country names.</p>
<p>The <b>isCC()</b> method verifies, that passed country code is a legal one and returns it in upper case. Otherwise it returns empty string.</p>
<p>The <b>getCCs()</b> method returns the reference to the internal hash, that contains all the country codes with corresponding them country names.</p> <h2>BUGS</h2>
<p>In addition to the country codes defined by ISO3166 standard this module also introduce 'UK' as a synonim for 'GB' and 'EU' as additional 'virtual' name for the Europe itself.</p> <h2>AUTHOR</h2>
<p>Timur Bakeyev, timur@ripe.net</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
