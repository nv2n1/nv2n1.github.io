---
title: "HTML::Widgets::NavMenu(3)"
name: "html-widgets-navmenu"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widgets-navmenu/"
description: "HTML::Widgets::NavMenu – A Perl Module for Generating HTML Navigation Menus"
---

<p>HTML::Widgets::NavMenu – A Perl Module for Generating HTML Navigation Menus</p> <h2>VERSION</h2>
<p>version 1.1000</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Widgets::NavMenu;
    my $nav_menu =
        HTML::Widgets::NavMenu-&gt;new(
            'path_info' =&gt; "/me/",
            'current_host' =&gt; "default",
            'hosts' =&gt;
            {
                'default' =&gt;
                {
                    'base_url' =&gt; "http://www.hello.com/"
                },
            },
            'tree_contents' =&gt;
            {
                'host' =&gt; "default",
                'text' =&gt; "Top 1",
                'title' =&gt; "T1 Title",
                'expand_re' =&gt; "",
                'subs' =&gt;
                [
                    {
                        'text' =&gt; "Home",
                        'url' =&gt; "",
                    },
                    {
                        'text' =&gt; "About Me",
                        'title' =&gt; "About Myself",
                        'url' =&gt; "me/",
                    },
                ],
            },
        );
    my $results = $nav_menu-&gt;render();
    my $nav_menu_html = join("\n", @{$results-&gt;{'html'}});</code></pre><h2>DESCRIPTION</h2>
<p>This module generates a navigation menu for a site. It can also generate a complete site map, a path of leading components, and also keeps track of navigation links (&quot;Next&quot;, &quot;Prev&quot;, &quot;Up&quot;, etc.) You can start from the example above and see more examples in the tests, in the &quot;examples/&quot; directory of the HTML-Widgets-NavMenu tarball, and complete working sites in the version control repositories at &lt;https://www.shlomifish.org/meta/site-source/&gt; and &lt;https://perl-begin.org/source/&gt; .</p> <h2>USAGE</h2> <h3>my $nav_menu = HTML::Widgets::NavMenu-&gt;new(@args)</h3>
<p>To use this module call the constructor with the following named arguments:</p>
<dl> 
<dt>hosts</dt> 
<dd>This should be a hash reference that maps host-IDs to another hash reference that contains information about the hosts. An HTML::Widgets::NavMenu navigation menu can spread across pages in several hosts, which will link from one to another using relative URLs if possible and fully-qualified (i.e: &quot;http://&quot;) URLs if not. <p>Currently the only key required in the hash is the &quot;base_url&quot; one that points to a string containing the absolute URL to the sub-site. The base URL may have trailing components if it does not reside on the domain's root directory.</p> <p>An optional key that is required only if you wish to use the &quot;site_abs&quot; url_type (see below), is &quot;trailing_url_base&quot;, which denotes the component of the site that appears after the hostname. For &quot;http://www.myhost.com/~myuser/&quot; it is &quot;/~myuser/&quot;.</p> <p>Here's an example for a minimal hosts value:</p>  <pre>            'hosts' =&gt;
            {
                'default' =&gt;
                {
                    'base_url' =&gt; &quot;http://www.hello.com/&quot;,
                    'trailing_url_base' =&gt; &quot;/&quot;,
                },
            },
    </pre> <p>And here's a two-hosts value from my personal site, which is spread across two sites:</p>  <pre>    'hosts' =&gt;
    {
        't2' =&gt;
        {
            'base_url' =&gt; &quot;http://www.shlomifish.org/&quot;,
            'trailing_url_base' =&gt; &quot;/&quot;,
        },
        'vipe' =&gt;
        {
            'base_url' =&gt; &quot;http://vipe.technion.ac.il/~shlomif/&quot;,
            'trailing_url_base' =&gt; &quot;/~shlomif/&quot;,
        },
    },
    </pre> </dd> 
<dt>current_host</dt> 
<dd>This parameter indicate which host-ID of the hosts in &quot;hosts&quot; is the one that the page for which the navigation menu should be generated is. This is important so cross-site and inner-site URLs will be handled correctly.</dd> 
<dt>path_info</dt> 
<dd>This is the path relative to the host's &quot;base_url&quot; of the currently displayed page. The path should start with a &quot;/&quot;-character, or otherwise a re-direction excpetion will be thrown (this is done to aid in using this module from within CGI scripts).</dd> 
<dt>tree_contents</dt> 
<dd>This item gives the complete tree for the navigation menu. It is a nested Perl data structure, whose syntax is fully explained in the section &quot;The Input Tree of Contents&quot;.</dd> 
<dt>ul_classes</dt> 
<dd>This is an optional parameter whose value is a reference to an array that indicates the values of the class=&quot;&quot; arguments for the &quot;&lt;ul&gt;&quot; tags whose depthes are the indexes of the array. <p>For example, assigning:</p>  <pre>    'ul_classes' =&gt; [ &quot;FirstClass&quot;, &quot;second myclass&quot;, &quot;3C&quot; ],
    </pre> <p>Will assign &quot;FirstClass&quot; as the class of the top-most ULs, &quot;second myclass&quot; as the classes of the ULs inner to it, and &quot;3C&quot; as the class of the ULs inner to the latter ULs.</p> <p>If classes are undef, the UL tag will not contain a class parameter.</p> </dd> 
<dt>no_leading_dot</dt> 
<dd>When this parameter is set to 1, the object will try to generate URLs that do not start with &quot;./&quot; when possible. That way, the generated markup will be a little more compact. This option is not enabled by default for backwards compatibility, but is highly recommended.</dd> 
<dt>coords_stop</dt> 
<dd>Experimental ( Boolean ; defaults to false ). <b>TBD:</b> for use by &lt;https://www.shlomifish.org/meta/site-source/&gt; .</dd>
</dl>
<p>A complete invocation of an HTML::Widgets::NavMenu constructor can be found in the SYNOPSIS above.</p>
<p>After you _init an instance of the navigation menu object, you need to get the results using the render function.</p> <h3>$results = $nav_menu-&gt;<b>render()</b></h3>
<p><b>render()</b> should be called after a navigation menu object is constructed to prepare the results and return them. It returns a hash reference with the following keys:</p>
<dl> 
<dt>'html'</dt> 
<dd>This key points to a reference to an array that contains the tags for the HTML. One can join these tags to get the full HTML. It is possible to delimit them with newlines, if one wishes the markup to be easier to read.</dd> 
<dt>'leading_path'</dt> 
<dd>This is a reference to an array of node description objects. These indicate the intermediate pages in the site that lead from the front page to the current page. The methods supported by the class of these objects is described below under &quot;The Node Description Component Class&quot;.</dd> 
<dt>'nav_links_obj'</dt> 
<dd>This points to a hash reference whose keys are link IDs for the Firefox &quot;Site Navigation Toolbar&quot; ( &lt;http://www.bolwin.com/software/snb.shtml&gt; ) and compatible programs, and its values are Node Description objects. (see &quot;The Node Description Class&quot; below). Here's a sample code that renders the links as &quot;&lt;link rel=...&gt;&quot; into the page header:  <pre>    my $nav_links = $results-&gt;{'nav_links_obj'};
    # Sort the keys so their order will be preserved
    my @keys = (sort { $a cmp $b } keys(%$nav_links));
    foreach my $key (@keys)
    {
        my $value = $nav_links-&gt;{$key};
        my $url = CGI::escapeHTML($value-&gt;direct_url());
        my $title = CGI::escapeHTML($value-&gt;title());
        print {$fh} &quot;&lt;link rel=\&quot;$key\&quot; href=\&quot;$url\&quot; title=\&quot;$title\&quot; /&gt;\n&quot;;
    }
    </pre> </dd> 
<dt>'nav_links'</dt> 
<dd>This points to a hash reference whose keys are link IDs compatible with the Firefox Site Navigation ( &lt;http://cdn.mozdev.org/linkToolbar/&gt; ) and its values are the URLs to these links. This key/value pair is provided for backwards compatibility with older versions of HTML::Widgets::NavMenu. In new code, one is recommended to use 'nav_links_obj' instead. <p>This sample code renders the links as &quot;&lt;link rel=...&gt;&quot; into the page header:</p>  <pre>    my $nav_links = $results-&gt;{'nav_links'};
    # Sort the keys so their order will be preserved
    my @keys = (sort { $a cmp $b } keys(%$nav_links));
    foreach my $key (@keys)
    {
        my $url = $nav_links-&gt;{$key};
        print {$fh} &quot;&lt;link rel=\&quot;$key\&quot; href=\&quot;&quot; .
            CGI::escapeHTML($url) . &quot;\&quot; /&gt;\n&quot;;
    }
    </pre> </dd>
</dl> <h3>$results = $nav_menu-&gt;<b>render_jquery_treeview()</b></h3>
<p>Renders a fully expanded tree suitable for input to JQuery's treeview plugin: &lt;http://bassistance.de/jquery-plugins/jquery-plugin-treeview/&gt; - otherwise the same as <b>render()</b> .</p> <h3>$text = $nav_menu-&gt;<b>gen_site_map()</b></h3>
<p>This function can be called to generate a site map based on the tree of contents. It returns a reference to an array containing the tags of the site map.</p> <h3>$url = $nav_menu-&gt;get_cross_host_rel_url_ref({...})</h3>
<p>This function can be called to calculate a URL to a different part of the site. It accepts four named arguments, passed as a hash-ref:</p>
<dl> 
<dt>'host'</dt> 
<dd>This is the host ID</dd> 
<dt>'host_url'</dt> 
<dd>This is URL within the host.</dd> 
<dt>'url_type'</dt> 
<dd>'rel', 'full_abs' or 'site_abs'.</dd> 
<dt>'url_is_abs'</dt> 
<dd>A flag that indicates if 'host_url' is already absolute.</dd>
</dl> <h3>$url = $nav_menu-&gt;get_cross_host_rel_url(...)</h3>
<p>This is like <b>get_cross_host_rel_url_ref()</b> except that the arguments are clobbered into the arguments list. It is kept here for compatibility sake.</p> <h2>The Input Tree of Contents</h2>
<p>The input tree is a nested Perl data structure that represnets the tree of the site. Each node is respresented as a Perl hash reference, with its sub-nodes contained in an array reference of its 'subs' value. A non-existent 'subs' means that the node is a leaf and has no sub-nodes.</p>
<p>The top-most node is mostly a dummy node, that just serves as the father of all other nodes.</p>
<p>Following is a listing of the possible values inside a node hash and what their respective values mean.</p>
<dl> 
<dt>'host'</dt> 
<dd>This is the host-ID of the host as found in the 'hosts' key to the navigation menu object constructor. It implicitly propagates downwards in the tree. (i.e: all nodes of the sub-tree spanning from the node will implicitly have it as their value by default.) <p>Generally, a host must always be specified and so the first node should specify it.</p> </dd> 
<dt>'url'</dt> 
<dd>This contains the URL of the node within the host. The URL should not contain a leading slash. This value does not propagate further. <p>The URL should be specified for every nodes except separators and the such.</p> </dd> 
<dt>'text'</dt> 
<dd>This is the text that will be presented to the user as the text of the link inside the navigation bar. E.g.: if 'text' is &quot;Hi There&quot;, then the link will look something like this:  <pre>    &lt;a href=&quot;my-url/&quot;&gt;Hi There&lt;/a&gt;
    </pre> <p>Or</p>  <pre>    &lt;b&gt;Hi There&lt;/b&gt;
    </pre> <p>if it's the current page. Not that this text is rendered into HTML as is, and so should be escaped to prevent HTML-injection attacks.</p> </dd> 
<dt>'title'</dt> 
<dd>This is the text of the link tag's title attribute. It is also not processed and so the user of the module should make sure it is escaped if needed, to prevent HTML-injection attacks. It is optional, and if not specified, no title will be presented.</dd> 
<dt>'subs'</dt> 
<dd>This item, if specified, should point to an array reference containing the sub-nodes of this item, in order.</dd> 
<dt>'separator'</dt> 
<dd>This key if specified and true indicate that the item is a separator, which should just leave a blank line in the HTML. It is best to accompany it with 'skip' (see below). <p>If 'separator' is specified, it is usually meaningless to specify all other node keys except 'skip'.</p> </dd> 
<dt>'skip'</dt> 
<dd>This key if true, indicates that the node should be skipped when traversing site using the Mozilla navigation links. Instead the navigation will move to the next or previous nodes.</dd> 
<dt>'hide'</dt> 
<dd>This key if true indicates that the item should be part of the site's flow and site map, but not displayed in the navigation menu.</dd> 
<dt>'role'</dt> 
<dd>This indicates a role of an item. It is similar to a CSS class, or to DocBook's &quot;role&quot; attribute, only induces different HTML markup. The vanilla HTML::Widgets::NavMenu does not distinguish between any roles, but see HTML::Widgets::NavMenu::HeaderRole.</dd> 
<dt>'expand'</dt> 
<dd>This specifies a predicate (a Perl value that is evaluated to a boolean value, see &quot;Predicate Values&quot; below.) to be matched against the path and current host to determine if the navigation menu should be expanded at this node. If it does, all of the nodes up to it will expand as well.</dd> 
<dt>'show_always'</dt> 
<dd>This value if true, indicates that the node and all nodes below it (until 'show_always' is explicitly set to false) must be always displayed. Its function is similar to 'expand_re' but its propagation semantics the opposite.</dd> 
<dt>'url_type'</dt> 
<dd>This specifies the URL type to use to render this item. It can be: <p>1. &quot;rel&quot; - the default. This means a fully relative URL (if possible), like &quot;../../me/about.html&quot;.</p> <p>2. &quot;site_abs&quot; - this uses a URL absolute to the site, using a slash at the beginning. Like &quot;/~shlomif/me/about.html&quot;. For this to work the current host needs to have a 'trailing_url_base' value set.</p> <p>3. &quot;full_abs&quot; - this uses a fully qualified URL (e.g: with &quot;http://&quot; at the beginning, even if both the current path and the pointed path belong to the same host. Something like &quot;http://www.shlomifish.org/me/about.html&quot;.</p> </dd> 
<dt>'rec_url_type'</dt> 
<dd>This is similar to 'url_type' only it recurses, to the sub-tree of the node. If both 'url_type' and 'rec_url_type' are specified for a node, then the value of 'url_type' will hold.</dd> 
<dt>'url_is_abs'</dt> 
<dd>This flag, if true, indicates that the URL specified by the 'url' key is an absolute URL like &quot;http://www.myhost.com/&quot; and should not be treated as a path within the site. All links to the page associated with this node will contain the URL verbatim. <p>Note that using absolute URLs as part of the site flow is discouraged because once they are accessed, the navigation within the primary site is lost. A better idea would be to create a separate page within the site, that will link to the external URL.</p> </dd> 
<dt>li_id</dt> 
<dd>This is the HTML ID attribute that will be assigned to the specific &quot;&lt;li&gt;&quot; tag of the navigation menu. So if you have:  <pre>    'tree_contents' =&gt;
    {
        'host' =&gt; &quot;default&quot;,
        'text' =&gt; &quot;Top 1&quot;,
        'title' =&gt; &quot;T1 Title&quot;,
        'expand_re' =&gt; &quot;&quot;,
        'subs' =&gt;
        [
            {
                'text' =&gt; &quot;Home&quot;,
                'url' =&gt; &quot;&quot;,
            },
            {
                'text' =&gt; &quot;About Me&quot;,
                'title' =&gt; &quot;About Myself&quot;,
                'url' =&gt; &quot;me/&quot;,
                'li_id' =&gt; 'about_me',
            },
        ],
    },
    </pre> <p>Then the HTML for the About me will look something like:</p>  <pre>    &lt;li id=&quot;about_me&quot;&gt;
    &lt;a href=&quot;me/ title=&quot;About Myself&quot;&gt;About Me&lt;/a&gt;
    &lt;/li&gt;
    </pre> </dd>
</dl> <h2>Predicate Values</h2>
<p>An explicitly specified predicate value is a hash reference that contains one of the following three keys with their appropriate values:</p>
<dl> 
<dt>'cb' =&gt; \&amp;predicate_func</dt> 
<dd>This specifies a sub-routine reference (or &quot;callback&quot; or &quot;cb&quot;), that will be called to determine the result of the predicate. It accepts two named arguments - 'path_info' which is the path of the current page (without the leading slash) and 'current_host' which is the ID of the current host. <p>Here is an example for such a callback:</p>  <pre>    sub predicate_cb1
    {
        my %args = (@_);
        my $host = $args{'current_host'};
        my $path = $args{'path_info'};
        return (($host eq &quot;true&quot;) &amp;&amp; ($path eq &quot;mypath/&quot;));
    }
    </pre> </dd> 
<dt>'re' =&gt; $regexp_string</dt> 
<dd>This specifies a regular expression to be matched against the path_info (regardless of what current_host is), to determine the result of the predicate.</dd> 
<dt>'bool' =&gt; [ 0 | 1 ]</dt> 
<dd>This specifies the constant boolean value of the predicate.</dd>
</dl>
<p>Note that if 'cb' is specified then both 're' and 'bool' will be ignored, and 're' over-rides 'bool'.</p>
<p>Orthogonal to these keys is the 'capt' key which specifies whether this expansion &quot;captures&quot; or not. This is relevant to the behaviour in the breadcrumbs' trails, if one wants the item to appear there or not. The default value is true.</p>
<p>If the predicate is not a hash reference, then HTML::Widgets::NavMenu will try to guess what it is. If it's a sub-routine reference, it will be an implicit callback. If it's one of the values &quot;0&quot;, &quot;1&quot;, &quot;yes&quot;, &quot;no&quot;, &quot;true&quot;, &quot;false&quot;, &quot;True&quot;, &quot;False&quot; it will be considered a boolean. If it's a different string, a regular expression match will be attempted. Else, an excpetion will be thrown.</p>
<p>Here are some examples for predicates:</p>

<pre>    # Always expand.
    'expand' =&gt; { 'bool' =&gt; 1, };
    # Never expand.
    'expand' =&gt; { 'bool' =&gt; 0, };
    # Expand under home/
    'expand' =&gt; { 're' =&gt; &quot;^home/&quot; },
    # Expand under home/ when the current host is &quot;foo&quot;
    sub expand_path_home_host_foo
    {
        my %args = (@_);
        my $host = $args{'current_host'};
        my $path = $args{'path_info'};
        return (($host eq &quot;foo&quot;) &amp;&amp; ($path =~ m!^home/!));
    }
    'expand' =&gt; { 'cb' =&gt; \&amp;expand_path_home_host_foo, },
</pre> <h2>The Node Description Class</h2>
<p>When retrieving the leading path or the &quot;nav_links_obj&quot;, an array of objects is returned. This section describes the class of these objects, so one will know how to use them.</p>
<p>Basically, it is an object that has several accessors. The accessors are:</p>
<dl> 
<dt>host</dt> 
<dd>The host ID of this node.</dd> 
<dt>host_url</dt> 
<dd>The URL of the node within the host. (one given in its 'url' key).</dd> 
<dt>label</dt> 
<dd>The label of the node. (one given in its 'text' key). This is not SGML-escaped.</dd> 
<dt>title</dt> 
<dd>The title of the node. (that can be assigned to the URL 'title' attribute). This is not SGML-escaped.</dd> 
<dt>direct_url</dt> 
<dd>A direct URL (usable for inclusion in an A tag ) from the current page to this page.</dd> 
<dt>url_type</dt> 
<dd>This is the &quot;url_type&quot; (see above) that holds for this node.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See the article Shlomi Fish wrote for Perl.com for a gentle introduction to HTML-Widgets-NavMenu:</p>
<p>&lt;http://www.perl.com/pub/a/2005/07/07/navwidgets.html&gt;</p>
<dl> 
<dt>HTML::Widgets::NavMenu::HeaderRole</dt> 
<dd>An HTML::Widgets::NavMenu sub-class that contains support for another role. Used for the navigation menu in &lt;http://perl-begin.org/&gt;.</dd> 
<dt>HTML::Widget::SideBar</dt> 
<dd>A module written by Yosef Meller for maintaining a navigation menu. HTML::Widgets::NavMenu originally utilized it, but no longer does. This module does not makes links relative on its own, and tends to generate a lot of JavaScript code by default. It also does not have too many automated test scripts.</dd> 
<dt>HTML::Menu::Hierarchical</dt> 
<dd>A module by Don Owens for generating hierarchical HTML menus. I could not quite understand its tree traversal semantics, so I ended up not using it. It also seems to require that each of the tree nodes will have a unique ID.</dd> 
<dt>HTML::Widgets::Menu</dt> 
<dd>This module also generates a navigation menu. The CPAN version is relatively old, and the author sent me a newer version. After playing with it a bit, I realized that I could not get it to do what I want (but I cannot recall why), so I abandoned it.</dd>
</dl> <h2>AUTHORS</h2>
<p>Shlomi Fish, &lt;shlomif@cpan.org&gt;, &lt;http://www.shlomifish.org/&gt; .</p> <h2>THANKS</h2>
<p>Thanks to Yosef Meller (&lt;https://metacpan.org/author/YOSEFM&gt;) for writing the module HTML::Widget::SideBar on which initial versions of these modules were based. (Albeit his code is no longer used here.)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, Shlomi Fish. All rights reserved.</p>
<p>You can use, modify and distribute this module under the terms of the MIT Expat license. ( &lt;http://www.opensource.org/licenses/mit-license.php&gt; ).</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/HTML-Widgets-NavMenu&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=HTML-Widgets-NavMenu&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/HTML-Widgets-NavMenu&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/H/HTML-Widgets-NavMenu&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=HTML-Widgets-NavMenu&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=HTML::Widgets::NavMenu&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-html-widgets-navmenu at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=HTML-Widgets-NavMenu&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-HTML-Widgets-NavMenu&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-HTML-Widgets-NavMenu.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-HTML-Widgets-NavMenu/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005 by Shlomi Fish.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
