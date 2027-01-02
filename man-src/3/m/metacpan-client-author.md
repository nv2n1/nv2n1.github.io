---
title: "MetaCPAN::Client::Author(3)"
name: "metacpan-client-author"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-author/"
description: "MetaCPAN::Client::Author – An Author data object"
---

<p>MetaCPAN::Client::Author – An Author data object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>    my $author = $mcpan-&gt;author('MICKEY');</code></pre><h2>DESCRIPTION</h2>
<p>a MetaCPAN author entity object.</p> <h2>ATTRIBUTES</h2> <h3>pauseid</h3>
<p>The author's pause id, which is a string like &quot;MICKEY&quot; or &quot;XSAWYERX&quot;.</p> <h3>name</h3>
<p>The author's full name, if they've provided this in their MetaCPAN profile. This may contain Unicode characters.</p> <h3>ascii_name</h3>
<p>An ASCII-only version of the author's full name, if they've provided this in their MetaCPAN profile.</p> <h3>city</h3>
<p>The author's city, if they've provided this in their MetaCPAN profile.</p> <h3>region</h3>
<p>The author's region, if they've provided this in their MetaCPAN profile.</p> <h3>country</h3>
<p>The author's country, if they've provided this in their MetaCPAN profile.</p> <h3>updated</h3>
<p>An ISO8601 datetime string like &quot;2016-11-19T12:41:46&quot; indicating when the author last updated their MetaCPAN profile. This is always provided in UTC.</p> <h3>dir</h3>
<p>The author's CPAN directory, which is something like &quot;id/P/PE/PERLER&quot;.</p> <h3>gravatar_url</h3>
<p>The author's gravatar.com user URL, if they have one. This URL is generated using PAUSEID@cpan.org.</p> <h3>user</h3>
<p>The user's internal MetaCPAN id.</p> <h3>donation</h3>
<p>This is an arrayref containing zero or more hashrefs. Each hashref contains two keys, &quot;name&quot; and &quot;id&quot;. The known names are currently &quot;paypal&quot;, &quot;wishlist&quot;, and &quot;flattr&quot;. The id will be an appropriate id or URL for the thing in question.</p>
<p>This may be empty if the author has not provided this information in their MetaCPAN profile.</p>
<p>For example:</p>

<pre>    [
        { &quot;name&quot; =&gt; &quot;paypal&quot;,   &quot;id&quot; =&gt; &quot;brian.d.foy@gmail.com&quot; },
        { &quot;name&quot; =&gt; &quot;wishlist&quot;, &quot;id&quot; =&gt; &quot;http://amzn.com/w/4O7IX9ZNQJR&quot; },
    ],
</pre> <h3>email</h3>
<p>This is an arrayref containing zero or more email addresses that the author has added to their MetaCPAN profile. Note that this does <i>not</i> include the &quot;AUTHOR@cpan.org&quot; email address that all CPAN authors have.</p> <h3>website</h3>
<p>This is an arrayref of website URLs provided by the author in their MetaCPAN profile.</p> <h3>profile</h3>
<p>This is an arrayref containing zero or more hashrefs. Each hashref contains two keys, &quot;name&quot; and &quot;id&quot;. The names are things like &quot;github&quot; or &quot;stackoverflow&quot;. The id will be an appropriate id for the site in question.</p>
<p>For example:</p>

<pre>    [
        { name =&gt; &quot;amazon&quot;,        id =&gt; &quot;B002MRC39U&quot;  },
        { name =&gt; &quot;stackoverflow&quot;, id =&gt; &quot;brian-d-foy&quot; },
    ]
</pre>
<p>This may be empty if the author has not provided this information in their MetaCPAN profile.</p> <h3>perlmongers</h3>
<p>This is an arrayref containing zero or more hashrefs. Each hashref contains two keys, &quot;name&quot; and &quot;url&quot;. The names are things like &quot;Minneapolis.pm&quot;.</p>
<p>This may be empty if the author has not provided this information in their MetaCPAN profile.</p> <h3>links</h3>
<p>This is a hashref where the keys are a link type, and the values are URLs. The currently known keys are:</p>
<ul> <li>cpan_directory <p>The author's CPAN directory.</p> </li> <li>cpantesters_reports <p>The author's CPAN Testers Reports page.</p> </li> <li>cpantesters_matrix <p>The author's CPAN Testers matrix page.</p> </li> <li>cpants <p>The author's CPANTS page.</p> </li> <li>metacpan_explorer <p>A link to the MetaCPAN explorer site pre-populated with a request for the author's profile.</p> </li>
</ul> <h3>blog</h3>
<p>This is an arrayref containing zer or more hashrefs. Each hashref contains two keys, &quot;url&quot; and &quot;feed&quot;. For example:</p>

<pre>    {
        url  =&gt; &quot;http://blogs.perl.org/users/brian_d_foy/&quot;,
        feed =&gt; &quot;http://blogs.perl.org/users/brian_d_foy/atom.xml&quot;,
    }
</pre> <h3>release_count</h3>
<p>This is a hashref containing counts for various types of releases. The known keys are:</p>
<ul> <li>cpan <p>The total number of distribution uplaods the author currently has on CPAN.</p> </li> <li>latest <p>The total number of unique distributions the author currently has on CPAN.</p> </li> <li>backpan-only <p>The number of distribution uploads currently only available via BackPAN.</p> </li>
</ul> <h3>extra</h3>
<p>Returns a hashref. The contents of this are entirely arbitrary and will vary by author.</p> <h2>METHODS</h2> <h3>BUILDARGS</h3>
<p>Ensures format of the input.</p> <h3>releases</h3>
<pre>    my $releases = $author-&gt;releases();
</pre>
<p>This method returns a MetaCPAN::Client::ResultSet of MetaCPAN::Client::Release objects. It includes all of the author's releases with the &quot;latest&quot; status.</p> <h3>metacpan_url</h3>
<p>Returns a link to the author's page on MetaCPAN.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
