---
title: "Chemistry::File::Formula(3)"
name: "chemistry-file-formula"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-file-formula/"
description: "Chemistry::File::Formula – Molecular formula reader/formatter"
---

<p>Chemistry::File::Formula – Molecular formula reader/formatter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chemistry::File::Formula;
    my $mol = Chemistry::Mol-&gt;parse("H2O");
    print $mol-&gt;print(format =&gt; formula);
    print $mol-&gt;formula;    # this is a shorthand for the above 
    print $mol-&gt;print(format =&gt; formula, 
        formula_format =&gt; "%s%d{&lt;sub&gt;%d&lt;/sub&gt;});</code></pre><h2>DESCRIPTION</h2>
<p>This module converts a molecule object to a string with the formula and back. It registers the 'formula' format with Chemistry::Mol. Besides its obvious use, it is included in the Chemistry::Mol distribution because it is a very simple example of a Chemistry::File derived I/O module.</p> <h3>Writing formulas</h3>
<p>The format can be specified as a printf-like string with the following control sequences, which are specified with the formula_format parameter to $mol-&gt;print or $mol-&gt;write.</p>
<dl> 
<dt>%s symbol</dt> 
 
<dt>%D number of atoms</dt> 
 
<dt>%d number of atoms, included only when it is greater than one</dt> 
 
<dt>%d{substr} substr is only included when number of atoms is greater than one</dt> 
 
<dt>%j{substr} substr is inserted between the formatted string for each element. (The 'j' stands for 'joiner'.) The format should have only one joiner, but its location in the format string doesn't matter.</dt> 
 
<dt>%% a percent sign</dt> 

</dl>
<p>If no format is specified, the default is &quot;%s%d&quot;. Some examples follow. Let's assume that the formula is C2H6O, as it would be formatted by default.</p>
<dl> 
<dt>&quot;%s%D&quot;</dt> 
<dd>Like the default, but include explicit indices for all atoms. The formula would be formatted as &quot;C2H6O1&quot;</dd> 
<dt>&quot;%s%d{&lt;sub&gt;%d&lt;/sub&gt;}&quot;</dt> 
<dd>HTML format. The output would be &quot;C&lt;sub&gt;2&lt;/sub&gt;H&lt;sub&gt;6&lt;/sub&gt;O&quot;.</dd> 
<dt>&quot;%D %s%j{, }&quot;</dt> 
<dd>Use a comma followed by a space as a joiner. The output would be &quot;2 C, 6 H, 1 O&quot;.</dd>
</dl>
<p><i>Symbol Sort Order</i></p>
<p>The elements in the formula are sorted by default in the &quot;Hill order&quot;, which means that:</p>
<p>1) if the formula contains carbon, C goes first, followed by H, and the rest of the symbols in alphabetical order. For example, &quot;CH2BrF&quot;.</p>
<p>2) if there is no carbon, all the symbols (including H) are listed alphabetically. For example, &quot;BrH&quot;.</p>
<p>It is possible to supply a custom sorting subroutine with the 'formula_sort' option. It expects a subroutine reference that takes a hash reference describing the formula (similar to what is returned by parse_formula, discussed below), and that returns a list of symbols in the desired order.</p>
<p>For example, this will sort the symbols in reverse asciibetical order:</p>

<pre>    my $formula = $mol-&gt;print(
        format          =&gt; 'formula',
        formula_sort    =&gt; sub {
            my $formula_hash = shift;
            return reverse sort keys %$formula_hash;
        }
    );
</pre> <h3>Parsing Formulas</h3>
<p>Formulas can also be parsed back into Chemistry::Mol objects. The formula may have parentheses and square or triangular brackets, and it may have the following abbreviations:</p>

<pre>    Me =&gt; '(CH3)',
    Et =&gt; '(CH3CH2)',
    Bu =&gt; '(C4H9)',
    Bn =&gt; '(C6H5CH2)',
    Cp =&gt; '(C5H5)',
    Ph =&gt; '(C6H5)',
    Bz =&gt; '(C6H5CO)',
</pre>
<p>The formula may also be preceded by a number, which multiplies the whole formula. Some examples of valid formulas:</p>

<pre>    Formula              Equivalent to
    --------------------------------------------------------------
    CH3(CH2)3CH3         C5H12
    C6H3Me3              C9H12
    2Cu[NH3]4(NO3)2      Cu2H24N12O12
    2C(C[C&lt;C&gt;5]4)3       C152
    2C(C(C(C)5)4)3       C152
    C 1 0 H 2 2          C10H22 (whitespace is completely ignored)
</pre>
<p>When a formula is parsed, a molecule object is created which consists of the set of the atoms in the formula (no bonds or coordinates, of course). The atoms are created in alphabetical order, so the molecule object for C2H5Br would have the atoms in the following sequence: Br, C, C, H, H, H, H, H.</p>
<p>If you don't want to create a molecule object, but would rather have a simple hash with the number of atoms for each element, use the &quot;parse_formula&quot; method:</p>

<pre>    my %formula = Chemistry::File::Formula-&gt;parse_formula(&quot;C2H6O&quot;);
    use Data::Dumper;
    print Dumper \%formula;
</pre>
<p>which prints something like</p>

<pre>    $VAR1 = {
              'H' =&gt; 6,
              'O' =&gt; 1,
              'C' =&gt; 2
            };
</pre>
<p>The &quot;parse_formula&quot; method is called internally by the &quot;parse_string&quot; method.</p>
<p><i>Non-integer numbers in formulas</i></p>
<p>The &quot;parse_formula&quot; method can also accept formulas that contain floating-point numbers, such as H1.5N0.5. The numbers must be positive, and numbers smaller than one should include a leading zero (e.g., 0.9, not .9).</p>
<p>When formulas with non-integer numbers of atoms are turned into molecule objects as described in the previous section, the number of atoms is always <b>rounded up</b>. For example, H1.5N0.5 will produce a molecule object with two hydrogen atoms and one nitrogen atom.</p>
<p>There is currently no way of <i>producing</i> formulas with non-integer numbers; perhaps a future version will include an &quot;occupancy&quot; property for atoms that will result in non-integer formulas.</p> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;https://github.com/perlmol/Chemistry-Mol&gt;</p> <h2>SEE ALSO</h2>
<p>Chemistry::Mol, Chemistry::File</p>
<p>For discussion about Hill order, just search the web for &quot;formula &quot;hill order&quot;&quot;. The original reference is <i>J. Am. Chem. Soc.</i> <b>1900</b>, <i>22</i>, 478-494. &lt;http://dx.doi.org/10.1021/ja02046a005&gt;.</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;.</p>
<p>Formula parsing code contributed by Brent Gregersen.</p>
<p>Patch for non-integer formulas by Daniel Scott.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
