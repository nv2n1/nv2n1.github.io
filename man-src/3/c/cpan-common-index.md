---
title: "CPAN::Common::Index(3)"
name: "cpan-common-index"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-common-index/"
description: "CPAN::Common::Index – Common library for searching CPAN modules, authors and distributions"
---

<p>CPAN::Common::Index – Common library for searching CPAN modules, authors and distributions</p> <h2>VERSION</h2>
<p>version 0.010</p> <h2>SYNOPSIS</h2>
<pre><code>    use CPAN::Common::Index::Mux::Ordered;
    use Data::Dumper;
    $index = CPAN::Common::Index::Mux::Ordered-&gt;assemble(
        MetaDB =&gt; {},
        Mirror =&gt; { mirror =&gt; "http://cpan.cpantesters.org" },
    );
    $result = $index-&gt;search_packages( { package =&gt; "Moose" } );
    print Dumper($result);
    # {
    #   package =&gt; 'MOOSE',
    #   version =&gt; '2.0802',
    #   uri     =&gt; "cpan:///distfile/ETHER/Moose-2.0802.tar.gz"
    # }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a common library for working with a variety of CPAN index services. It is intentionally minimalist, trying to use as few non-core modules as possible.</p>
<p>The &quot;CPAN::Common::Index&quot; module is an abstract base class that defines a common API. Individual backends deliver the API for a particular index.</p>
<p>As shown in the SYNOPSIS, one interesting application is multiplexing -- using different index backends, querying each in turn, and returning the first result.</p> <h2>METHODS</h2> <h3>search_packages (ABSTRACT)</h3>
<pre>    $result = $index-&gt;search_packages( { package =&gt; &quot;Moose&quot; });
    @result = $index-&gt;search_packages( \%advanced_query );
</pre>
<p>Searches the index for a package such as listed in the CPAN <i>02packages.details.txt</i> file. The query must be provided as a hash reference. Valid keys are</p>
<ul> <li>package -- a string, regular expression or code reference</li> <li>version -- a version number or code reference</li> <li>dist -- a string, regular expression or code reference</li>
</ul>
<p>If the query term is a string or version number, the query will be for an exact match. If a code reference, the code will be called with the value of the field for each potential match. It should return true if it matches.</p>
<p>Not all backends will implement support for all fields or all types of queries. If it does not implement either, it should &quot;decline&quot; the query with an empty return.</p>
<p>The return should be context aware, returning either a single result or a list of results.</p>
<p>The result must be formed as follows:</p>

<pre>    {
      package =&gt; 'MOOSE',
      version =&gt; '2.0802',
      uri     =&gt; &quot;cpan:///distfile/ETHER/Moose-2.0802.tar.gz&quot;
    }
</pre>
<p>The &quot;uri&quot; field should be a valid URI. It may be a URI::cpan or any other URI. (It is up to a client to do something useful with any given URI scheme.)</p> <h3>search_authors (ABSTRACT)</h3>
<pre>    $result = $index-&gt;search_authors( { id =&gt; &quot;DAGOLDEN&quot; });
    @result = $index-&gt;search_authors( \%advanced_query );
</pre>
<p>Searches the index for author data such as from the CPAN <i>01mailrc.txt</i> file. The query must be provided as a hash reference. Valid keys are</p>
<ul> <li>id -- a string, regular expression or code reference</li> <li>fullname -- a string, regular expression or code reference</li> <li>email -- a string, regular expression or code reference</li>
</ul>
<p>If the query term is a string, the query will be for an exact match. If a code reference, the code will be called with the value of the field for each potential match. It should return true if it matches.</p>
<p>Not all backends will implement support for all fields or all types of queries. If it does not implement either, it should &quot;decline&quot; the query with an empty return.</p>
<p>The return should be context aware, returning either a single result or a list of results.</p>
<p>The result must be formed as follows:</p>

<pre>    {
        id       =&gt; 'DAGOLDEN',
        fullname =&gt; 'David Golden',
        email    =&gt; 'dagolden@cpan.org',
    }
</pre>
<p>The &quot;email&quot; field may not reflect an actual email address. The 01mailrc file on CPAN often shows &quot;CENSORED&quot; when email addresses are concealed.</p> <h3>index_age</h3>
<pre>    $epoch = $index-&gt;index_age;
</pre>
<p>Returns the modification time of the index in epoch seconds. This may not make sense for some backends. By default it returns the current time.</p> <h3>refresh_index</h3>
<pre>    $index-&gt;refresh_index;
</pre>
<p>This ensures the index source is up to date. For example, a remote mirror file would be re-downloaded. By default, it does nothing.</p> <h3>attributes</h3>
<p>Return attributes and default values as a hash reference. By default returns an empty hash reference.</p> <h3>validate_attributes</h3>
<pre>    $self-&gt;validate_attributes;
</pre>
<p>This is called by the constructor to validate any arguments. Subclasses should override the default one to perform validation. It should not be called by application code. By default, it does nothing.</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/Perl-Toolchain-Gang/CPAN-Common-Index/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/Perl-Toolchain-Gang/CPAN-Common-Index&gt;</p>

<pre>  git clone https://github.com/Perl-Toolchain-Gang/CPAN-Common-Index.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>David Golden &lt;xdg@xdg.me&gt;</li> <li>Helmut Wollmersdorfer &lt;helmut@wollmersdorfer.at&gt;</li> <li>Kenichi Ishigaki &lt;ishigaki@cpan.org&gt;</li> <li>Shoichi Kaji &lt;skaji@cpan.org&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
