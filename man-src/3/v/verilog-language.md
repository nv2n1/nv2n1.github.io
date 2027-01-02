---
title: "Verilog::Language(3)"
name: "verilog-language"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-language/"
description: "Verilog::Language – Verilog language utilities"
---

<p>Verilog::Language – Verilog language utilities</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Language;
  $result = Verilog::Language::is_keyword("wire");  # true
  $result = Verilog::Language::is_compdirect("`notundef");  # false
  $result = Verilog::Language::number_value("4'b111");  # 8
  $result = Verilog::Language::number_bits("32'h1b");  # 32
  $result = Verilog::Language::number_signed("1'sh1");  # 1
  @vec    = Verilog::Language::split_bus("[31,5:4]");  # 31, 5, 4
  @vec    = Verilog::Language::split_bus_nocomma("[31:29]");  # 31, 30, 29
  $result = Verilog::Language::strip_comments("a/*b*/c");  # ac</code></pre><h2>DESCRIPTION</h2>
<p>Verilog::Language provides general utilities for using the Verilog Language, such as parsing numbers or determining what keywords exist. General functions will be added as needed.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>Verilog::Language::is_keyword($symbol_string)</dt> 
<dd>Return true if the given symbol string is a Verilog reserved keyword. Value indicates the language standard as per the `begin_keywords macro, '1364-1995', '1364-2001', '1364-2005', '1800-2005', '1800-2009', '1800-2012', '1800-2017', '1800-2023', or 'VAMS'.</dd> 
<dt>Verilog::Language::is_compdirect($symbol_string)</dt> 
<dd>Return true if the given symbol string is a Verilog compiler directive.</dd> 
<dt>Verilog::Language::is_gateprim($symbol_string)</dt> 
<dd>Return true if the given symbol is a built in gate primitive; for example &quot;buf&quot;, &quot;xor&quot;, etc.</dd> 
<dt>Verilog::Language::language_keywords($year)</dt> 
<dd>Returns a hash for keywords for given language standard year, where the value of the hash is the standard in which it was defined.</dd> 
<dt>Verilog::Language::language_standard($year)</dt> 
<dd>Sets the language standard to indicate what are keywords. If undef, all standards apply. The year is indicates the language standard as per the `begin_keywords macro, '1364-1995', '1364-2001', '1364-2005', '1800-2005' '1800-2009', '1800-2012', '1800-2017', or '1800-2023'.</dd> 
<dt>Verilog::Language::language_maximum</dt> 
<dd>Returns the greatest language currently standardized, presently '1800-2023'.</dd> 
<dt>Verilog::Language::number_bigint($number_string)</dt> 
<dd>Return the numeric value of a Verilog value stored as a Math::BigInt, or undef if incorrectly formed. You must 'use Math::BigInt' yourself before calling this function. Note bigints do not have an exact size, so NOT of a Math::BigInt may return a different value than verilog. See also number_value and number_bitvector.</dd> 
<dt>Verilog::Language::number_bits($number_string)</dt> 
<dd>Return the number of bits in a value string, or undef if incorrectly formed, _or_ not specified.</dd> 
<dt>Verilog::Language::number_bitvector($number_string)</dt> 
<dd>Return the numeric value of a Verilog value stored as a Bit::Vector, or undef if incorrectly formed. You must 'use Bit::Vector' yourself before calling this function. The size of the Vector will be that returned by number_bits.</dd> 
<dt>Verilog::Language::number_signed($number_string)</dt> 
<dd>Return true if the Verilog value is signed, else undef.</dd> 
<dt>Verilog::Language::number_value($number_string)</dt> 
<dd>Return the numeric value of a Verilog value, or undef if incorrectly formed. It ignores any signed Verilog attributes, but is is returned as a perl signed integer, so it may fail for over 31 bit values. See also number_bigint and number_bitvector.</dd> 
<dt>Verilog::Language::split_bus($bus)</dt> 
<dd>Return a list of expanded arrays. When passed a string like &quot;foo[5:1:2,10:9]&quot;, it will return a array with (&quot;foo[5]&quot;, &quot;foo[3]&quot;, ...). It correctly handles connectivity expansion also, so that &quot;x[1:0] = y[3:0]&quot; will get intuitive results.</dd> 
<dt>Verilog::Language::split_bus_nocomma($bus)</dt> 
<dd>As with split_bus, but faster. Only supports simple decimal colon separated array specifications, such as &quot;foo[3:0]&quot;.</dd> 
<dt>Verilog::Language::strip_comments($text)</dt> 
<dd>Return text with any // or /**/ comments stripped, correctly handing quoted strings. Newlines will be preserved in this process.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::EditFiles Verilog::Parser, Verilog::ParseSig, Verilog::Getopt</p>
<p>And the &lt;https://www.veripool.org/verilog-mode&gt;Verilog-Mode package for Emacs.</p>
