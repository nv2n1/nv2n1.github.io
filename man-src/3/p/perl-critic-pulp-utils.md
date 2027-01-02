---
title: "Perl::Critic::Pulp::Utils(3)"
name: "perl-critic-pulp-utils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-pulp-utils/"
description: "Perl::Critic::Pulp::Utils – shared helper code for the Pulp perlcritic add-on"
---

<p>Perl::Critic::Pulp::Utils – shared helper code for the Pulp perlcritic add-on</p> <h2>SYNOPSIS</h2>
<pre><code> use Perl::Critic::Pulp::Utils;</code></pre><h2>DESCRIPTION</h2>
<p>This is a bit of a grab bag, but works as far as it goes.</p> <h2>FUNCTIONS</h2> <h3>Element Functions</h3>
<dl> 
<dt>&quot;$pkgelem = Perl::Critic::Pulp::Utils::elem_package ($elem)&quot;</dt> 
<dd>$elem is a &quot;PPI::Element&quot;. Return the &quot;PPI::Statement::Package&quot; containing $elem, or &quot;undef&quot; if $elem is not in the scope of any package statement. <p>The search upwards begins with the element preceding $elem, so if $elem itself is a &quot;PPI::Statement::Package&quot; then that's not the one returned, instead its containing package.</p> </dd> 
<dt>&quot;$bool = Perl::Critic::Pulp::Utils::elem_in_BEGIN ($elem)&quot;</dt> 
<dd>Return true if $elem (a &quot;PPI::Element&quot;) is within a &quot;BEGIN&quot; block (ie. a &quot;PPI::Statement::Scheduled&quot; of type &quot;BEGIN&quot;).</dd> 
<dt>&quot;$bool = Perl::Critic::Pulp::Utils::elem_is_comma_operator ($elem)&quot;</dt> 
<dd>Return true if $elem (a &quot;PPI::Element&quot;) is a comma operator (&quot;PPI::Token::Operator&quot;), either &quot;,&quot; or &quot;=&gt;'.</dd>
</dl> <h3>Policy Parameter Functions</h3>
<dl> 
<dt>&quot;Perl::Critic::Pulp::Utils::parameter_parse_version ($self, $parameter, $str)&quot;</dt> 
<dd>This is designed for use as the &quot;parser&quot; field of a policy's &quot;supported_parameters&quot; entry for a parameter which is a version number.  <pre>    { name        =&gt; 'above_version',
      description =&gt; 'Check only above this version of Perl.',
      behavior    =&gt; 'string',
      parser      =&gt; \&amp;Perl::Critic::Pulp::Utils::parameter_parse_version,
    }
    </pre> <p>$str is parsed with the &quot;version.pm&quot; module. If valid then the parameter is set with &quot;$self-&gt;__set_parameter_value&quot; to the resulting &quot;version&quot; object (so for example field $self-&gt;{'_above_version'}). If invalid then an exception is thrown per &quot;$self-&gt;throw_parameter_value_exception&quot;.</p> </dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing is exported by default, but the functions can be requested in usual &quot;Exporter&quot; style,</p>

<pre>    use Perl::Critic::Pulp::Utils 'elem_in_BEGIN';
    if (elem_in_BEGIN($elem)) {
      # ...
    }
</pre>
<p>There's no &quot;:all&quot; tag since this module is meant as a grab-bag of functions and importing as-yet unknown things would be asking for name clashes.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, PPI</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
