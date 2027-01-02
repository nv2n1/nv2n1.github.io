---
title: "HTML::LinkList(3)"
name: "html-linklist"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-linklist/"
description: "HTML::LinkList – Create a 'smart' list of HTML links."
---

<p>HTML::LinkList – Create a 'smart' list of HTML links.</p> <h2>VERSION</h2>
<p>version 0.1701</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::LinkList qw(link_list);
    # default formatting
    my $html_links = link_list(current_url=&gt;$url,
                               urls=&gt;\@links_in_order,
                               labels=&gt;\%labels,
                               descriptions=&gt;\%desc);
    # paragraph with ' :: ' separators
    my $html_links = link_list(current_url=&gt;$url,
        urls=&gt;\@links_in_order,
        labels=&gt;\%labels,
        descriptions=&gt;\%desc,
        links_head=&gt;'&lt;p&gt;',
        links_foot=&gt;'&lt;/p&gt;',
        pre_item=&gt;'',
        post_item=&gt;''
        pre_active_item=&gt;'&lt;em&gt;',
        post_active_item=&gt;'&lt;/em&gt;',
        item_sep=&gt;" :: ");
    # multi-level list
    my $html_links = link_tree(
        current_url=&gt;$url,
        link_tree=&gt;\@list_of_lists,
        labels=&gt;\%labels,
        descriptions=&gt;\%desc);</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a number of functions for taking sets of URLs and labels and creating suitably formatted HTML. These links are &quot;smart&quot; because, if given the url of the current page, if any of the links in the list equal it, that item in the list will be formatted as a special label, not as a link; this is a Good Thing, since the user would be confused by clicking on a link back to the current page.</p>
<p>While many website systems have plugins for &quot;smart&quot; navbars, they are specialized for that system only, and can't be reused elsewhere, forcing people to reinvent the wheel. I hereby present one wheel, free to be reused by anybody; just the simple functions, a backend, which can be plugged into whatever system you want.</p>
<p>The default format for the HTML is to make an unordered list, but there are many options, enabling one to have a flatter layout with any separators you desire, or a more complicated list with differing formats for different levels.</p>
<p>The &quot;link_list&quot; function uses a simple list of links -- good for a simple navbar.</p>
<p>The &quot;link_tree&quot; function takes a set of nested links and makes the HTML for them -- good for making a table of contents, or a more complicated navbar.</p>
<p>The &quot;full_tree&quot; function takes a list of paths and makes a full tree of all the pages and index-pages in those paths -- good for making a site map.</p>
<p>The &quot;breadcrumb_trail&quot; function takes a url and makes a &quot;breadcrumb trail&quot; from it.</p>
<p>The &quot;nav_tree&quot; function creates a set of nested links to be used as a multi-level navbar; one can give it a list of paths (as for full_tree) and it will only show the links related to the current URL.</p> <h2>FUNCTIONS</h2>
<p>To export a function, add it to the 'use' call.</p>

<pre>    use HTML::LinkList qw(link_list);
</pre>
<p>To export all functions do:</p>

<pre>    use HTML::LinkList ':all';
</pre> <h3>link_list</h3>
<pre>    $links = link_list(
        current_url=&gt;$url,
        urls=&gt;\@links_in_order,
        labels=&gt;\%labels,
        descriptions=&gt;\%desc,
        pre_desc=&gt;' ',
        post_desc=&gt;'',
        links_head=&gt;'&lt;ul&gt;',
        links_foot=&gt;'&lt;/ul&gt;',
        pre_item=&gt;'&lt;li&gt;',
        post_item=&gt;'&lt;/li&gt;'
        pre_active_item=&gt;'&lt;em&gt;',
        post_active_item=&gt;'&lt;/em&gt;',
        item_sep=&gt;&quot;\n&quot;);
</pre>
<p>Generates a simple list of links, from list of urls (and optional labels) taking into account of the &quot;current&quot; URL.</p>
<p>This provides a large number of options to customize the appearance of the list. The default setup is for a simple UL list, but setting the options can enable you to make it something other than a list altogether, or add in CSS styles or classes to make it look just like you want.</p>
<p>Required:</p>
<dl> 
<dt>urls</dt> 
<dd>The urls in the order you want them displayed. If this list is empty, then nothing will be generated.</dd>
</dl>
<p>Options:</p>
<dl> 
<dt>current_url</dt> 
<dd>The link to the current page. If one of the links equals this, then that is deemed to be the &quot;active&quot; link and is just displayed as a label rather than a link.</dd> 
<dt>descriptions</dt> 
<dd>Optional hash of descriptions, to put next to the links. The keys of this hash are the urls.</dd> 
<dt>hide_ext</dt> 
<dd>If a site is hiding link extensions (such as using MultiViews with Apache) you may wish to hide the extensions (while using the full URLs to check various things). (default: 0 (false))</dd> 
<dt>item_sep</dt> 
<dd>String to put between items.</dd> 
<dt>labels</dt> 
<dd>A hash whose keys are links and whose values are labels. These are the labels for the links; if no label is given, then the last part of the link is used for the label, with some formatting.</dd> 
<dt>links_head</dt> 
<dd>String to begin the list with.</dd> 
<dt>links_foot</dt> 
<dd>String to end the list with.</dd> 
<dt>pre_desc</dt> 
<dd>String to prepend to each description.</dd> 
<dt>post_desc</dt> 
<dd>String to append to each description.</dd> 
<dt>pre_item</dt> 
<dd>String to prepend to each item.</dd> 
<dt>post_item</dt> 
<dd>String to append to each item.</dd> 
<dt>pre_active_item</dt> 
<dd>An additional string to put in front of each &quot;active&quot; item, after pre_item. The &quot;active&quot; item is the link which matches 'current_url'.</dd> 
<dt>pre_item_active</dt> 
<dd>INSTEAD of the &quot;pre_item&quot; string, use this string for active items</dd> 
<dt>post_active_item</dt> 
<dd>An additional string to append to each active item, before post_item.</dd> 
<dt>prefix_url</dt> 
<dd>A prefix to prepend to all the links. (default: empty string)</dd>
</dl> <h3>link_tree</h3>
<pre>    $links = link_tree(
        current_url=&gt;$url,
        link_tree=&gt;\@list_of_lists,
        labels=&gt;\%labels,
        descriptions=&gt;\%desc,
        pre_desc=&gt;' ',
        post_desc=&gt;'',
        links_head=&gt;'&lt;ul&gt;',
        links_foot=&gt;'&lt;/ul&gt;',
        subtree_head=&gt;'&lt;ul&gt;',
        subtree_foot=&gt;'&lt;/ul&gt;',
        pre_item=&gt;'&lt;li&gt;',
        post_item=&gt;'&lt;/li&gt;'
        pre_active_item=&gt;'&lt;em&gt;',
        post_active_item=&gt;'&lt;/em&gt;',
        item_sep=&gt;&quot;\n&quot;,
        tree_sep=&gt;&quot;\n&quot;,
        formats=&gt;\%formats);
</pre>
<p>Generates nested lists of links from a list of lists of links. This is useful for things such as table-of-contents or site maps.</p>
<p>By default, this will return UL lists, but this is highly configurable.</p>
<p>Required:</p>
<dl> 
<dt>link_tree</dt> 
<dd>A list of lists of urls, in the order you want them displayed. If a url is not in this list, it will not be displayed.</dd>
</dl>
<p>Options:</p>
<dl> 
<dt>current_url</dt> 
<dd>The link to the current page. If one of the links equals this, then that is deemed to be the &quot;active&quot; link and is just displayed as a label rather than a link.</dd> 
<dt>descriptions</dt> 
<dd>Optional hash of descriptions, to put next to the links. The keys of this hash are the urls.</dd> 
<dt>exclude_root_parent</dt> 
<dd>If this is true, then the &quot;current_parent&quot; display options are not used for the &quot;root&quot; (&quot;/&quot;) path, it isn't counted as a &quot;parent&quot; of the current_url.</dd> 
<dt>formats</dt> 
<dd>A reference to a hash containing advanced format settings. For example:  <pre>    my %formats = (
               # level 1 and onwards
               '1' =&gt; {
               tree_head=&gt;&quot;&lt;ol&gt;&quot;,
               tree_foot=&gt;&quot;&lt;/ol&gt;\n&quot;,
               },
               # level 2 and onwards
               '2' =&gt; {
               tree_head=&gt;&quot;&lt;ul&gt;&quot;,
               tree_foot=&gt;&quot;&lt;/ul&gt;\n&quot;,
               },
               # level 3 and onwards
               '3' =&gt; {
               pre_item=&gt;'(',
               post_item=&gt;')',
               item_sep=&gt;&quot;,\n&quot;,
               tree_sep=&gt;' -&gt; ',
               tree_head=&gt;&quot;&lt;br/&gt;\n&quot;,
               tree_foot=&gt;&quot;&quot;,
               }
              );
    </pre> <p>The formats hash enables you to control the formatting on a per-level basis. Each key of the hash corresponds to a level-number; the sub-hashes contain format arguments which will apply from that level onwards. If an argument isn't given in the sub-hash, then it will fall back to the previous level (or to the default, if there is no setting for that format-argument for a previous level).</p> <p>The only difference between the names of the arguments in the sub-hash and in the global format arguments is that instead of 'subtree_head' and subtree_foot' it uses 'tree_head' and 'tree_foot'.</p> </dd> 
<dt>hide_ext</dt> 
<dd>If a site is hiding link extensions (such as using MultiViews with Apache) you may wish to hide the extensions (while using the full URLs to check various things). (default: 0 (false))</dd> 
<dt>item_sep</dt> 
<dd>The string to separate each item.</dd> 
<dt>labels</dt> 
<dd>A hash whose keys are links and whose values are labels. These are the labels for the links; if no label is given, then the last part of the link is used for the label, with some formatting.</dd> 
<dt>links_head</dt> 
<dd>The string to prepend the top-level tree with. (default: &lt;ul&gt;)</dd> 
<dt>links_foot</dt> 
<dd>The string to append to the top-level tree. (default: &lt;/ul&gt;)</dd> 
<dt>pre_desc</dt> 
<dd>String to prepend to each description.</dd> 
<dt>post_desc</dt> 
<dd>String to append to each description.</dd> 
<dt>pre_item</dt> 
<dd>String to prepend to each item. (default: &lt;li&gt;)</dd> 
<dt>post_item</dt> 
<dd>String to append to each item. (default: &lt;/li&gt;)</dd> 
<dt>pre_active_item</dt> 
<dd>An additional string to put in front of each &quot;active&quot; item, after pre_item. The &quot;active&quot; item is the link which matches 'current_url'. (default: &lt;em&gt;)</dd> 
<dt>pre_item_active</dt> 
<dd>INSTEAD of the &quot;pre_item&quot; string, use this string for active items</dd> 
<dt>post_active_item</dt> 
<dd>An additional string to append to each active item, before post_item. (default: &lt;/em&gt;)</dd> 
<dt>pre_current_parent</dt> 
<dd>An additional string to put in front of a link which is a parent of the 'current_url' link, after pre_item.</dd> 
<dt>pre_item_current_parent</dt> 
<dd>INSTEAD of the &quot;pre_item&quot; string, use this for links which are parents of the 'current_url' link.</dd> 
<dt>post_current_parent</dt> 
<dd>An additional string to append to a link which is a parent of the 'current_url' link, before post_item.</dd> 
<dt>prefix_url</dt> 
<dd>A prefix to prepend to all the links. (default: empty string)</dd> 
<dt>subtree_head</dt> 
<dd>The string to prepend to lower-level trees. (default: &lt;ul&gt;)</dd> 
<dt>subtree_foot</dt> 
<dd>The string to append to lower-level trees. (default: &lt;/ul&gt;)</dd> 
<dt>tree_sep</dt> 
<dd>The string to separate each tree.</dd>
</dl> <h3>full_tree</h3>
<pre>    $links = full_tree(
        paths=&gt;\@list_of_paths,
        labels=&gt;\%labels,
        descriptions=&gt;\%desc,
        hide=&gt;$hide_regex,
        nohide=&gt;$nohide_regex,
        start_depth=&gt;0,
        end_depth=&gt;0,
        top_level=&gt;0,
        preserve_order=&gt;0,
        preserve_paths=&gt;0,
        ...
        );
</pre>
<p>Given a set of paths this will generate a tree of links in the style of <i>link_tree</i>. This will figure out all the intermediate paths and construct the nested structure for you, clustering parents and children together.</p>
<p>The formatting options are as for &quot;link_tree&quot;.</p>
<p>Required:</p>
<dl> 
<dt>paths</dt> 
<dd>A reference to a list of paths: that is, URLs relative to the top of the site. <p>For example, if the full URL is http://www.example.com/foo.html then the path is /foo.html</p> <p>If the full URL is http://www.example.com/~frednurk/foo.html then the path is /foo.html</p> <p>This does not require that every possible path be given; all the intermediate paths will be figured out from the list.</p> </dd>
</dl>
<p>Options:</p>
<dl> 
<dt>append_list</dt> 
<dd>Array of paths to append to the top-level links. They are used as-is, and are not part of the processing done to the &quot;paths&quot; list of paths. (see &quot;prepend_list&quot;)</dd> 
<dt>descriptions</dt> 
<dd>Optional hash of descriptions, to put next to the links. The keys of this hash are the paths.</dd> 
<dt>end_depth</dt> 
<dd>End your tree at this depth. If zero, then go all the way. (see &quot;start_depth&quot;)</dd> 
<dt>exclude_root_parent</dt> 
<dd>If this is true, then the &quot;current_parent&quot; display options are not used for the &quot;root&quot; (&quot;/&quot;) path, it isn't counted as a &quot;parent&quot; of the current_url.</dd> 
<dt>hide</dt> 
<dd>If the path matches this string, don't include it in the tree.</dd> 
<dt>hide_ext</dt> 
<dd>If a site is hiding link extensions (such as using MultiViews with Apache) you may wish to hide the extensions (while using the full URLs to check various things). (default: 0 (false))</dd> 
<dt>labels</dt> 
<dd>Hash containing replacement labels for one or more paths. If no label is given for '/' (the root path) then 'Home' will be used.</dd> 
<dt>last_subtree_head</dt> 
<dd>The string to prepend to the last lower-level tree. Only used if end_depth is not zero.</dd> 
<dt>last_subtree_foot</dt> 
<dd>The string to append to the last lower-level tree. Only used if end_depth is not zero.</dd> 
<dt>nohide</dt> 
<dd>If the path matches this string, it will be included even if it matches the 'hide' string.</dd> 
<dt>prefix_url</dt> 
<dd>A prefix to prepend to all the links. (default: empty string)</dd> 
<dt>prepend_list</dt> 
<dd>Array of paths to prepend to the top-level links. They are used as-is, and are not part of the processing done to the &quot;paths&quot; list of paths.</dd> 
<dt>preserve_order</dt> 
<dd>Preserve the ordering of the paths in the input list of paths; otherwise the links will be sorted alphabetically. Note that if preserve_order is true, the structure is at the whims of the order of the original list of paths, and so could end up odd-looking. (default: false)</dd> 
<dt>preserve_paths</dt> 
<dd>Do not extract intermediate paths or reorder the input list of paths. This speeds things up, but assumes that the input paths are complete and in good order. (default: false)</dd> 
<dt>start_depth</dt> 
<dd>Start your tree at this depth. Zero is the root, level 1 is the files/sub-folders in the root, and so on. (default: 0)</dd> 
<dt>top_level</dt> 
<dd>Decide which level is the &quot;top&quot; level. Useful when you set the start_depth to something greater than 1.</dd>
</dl> <h3>breadcrumb_trail</h3>
<pre>    $links = breadcrumb_trail(
                current_url=&gt;$url,
                labels=&gt;\%labels,
                descriptions=&gt;\%desc,
                links_head=&gt;'&lt;p&gt;',
                links_foot=&gt;&quot;\n&lt;/p&gt;&quot;,
                subtree_head=&gt;'',
                subtree_foot=&gt;&quot;\n&quot;,
                pre_item=&gt;'',
                post_item=&gt;'',
                pre_active_item=&gt;'&lt;em&gt;',
                post_active_item=&gt;'&lt;/em&gt;',
                item_sep=&gt;&quot;\n&quot;,
                tree_sep=&gt;' &amp;gt; ',
        ...
        );
</pre>
<p>Given the current url, make a breadcrumb trail from it. By default, this is laid out with '&gt;' separators, but it can be set up to give a nested set of UL lists (as for &quot;full_tree&quot;).</p>
<p>The formatting options are as for &quot;link_tree&quot;.</p>
<p>Required:</p>
<dl> 
<dt>current_url</dt> 
<dd>The current url to be made into a breadcrumb-trail.</dd>
</dl>
<p>Options:</p>
<dl> 
<dt>descriptions</dt> 
<dd>Optional hash of descriptions, to put next to the links. The keys of this hash are the urls.</dd> 
<dt>exclude_root_parent</dt> 
<dd>If this is true, then the &quot;current_parent&quot; display options are not used for the &quot;root&quot; (&quot;/&quot;) path, it isn't counted as a &quot;parent&quot; of the current_url.</dd> 
<dt>hide_ext</dt> 
<dd>If a site is hiding link extensions (such as using MultiViews with Apache) you may wish to hide the extensions (while using the full URLs to check various things). (default: 0 (false))</dd> 
<dt>labels</dt> 
<dd>Hash containing replacement labels for one or more URLS. If no label is given for '/' (the root path) then 'Home' will be used.</dd>
</dl> <h3>nav_tree</h3>
<pre>    $links = nav_tree(
        paths=&gt;\@list_of_paths,
        labels=&gt;\%labels,
        current_url=&gt;$url,
        hide=&gt;$hide_regex,
        nohide=&gt;$nohide_regex,
        preserve_order=&gt;1,
        descriptions=&gt;\%desc,
        ...
        );
</pre>
<p>This takes a list of links, and the current URL, and makes a nested navigation tree, consisting of (a) the top-level links (b) the links leading to the current URL (c) the links on the same level as the current URL, (d) the related links just above this level, depending on whether this is an index-page or a content page.</p>
<p>Optionally one can hide links which match match the 'hide' option.</p>
<p>The formatting options are as for &quot;link_tree&quot;, with some additions.</p>
<p>Required:</p>
<dl> 
<dt>current_url</dt> 
<dd>The link to the current page. If one of the links equals this, then that is deemed to be the &quot;active&quot; link and is just displayed as a label rather than a link. This is also used to determine which links to show and which ones to filter out.</dd> 
<dt>paths</dt> 
<dd>A reference to a list of paths: that is, URLs relative to the top of the site. <p>For example, if the full URL is http://www.example.com/foo.html then the path is /foo.html</p> <p>This does not require that every possible path be given; all the intermediate paths will be figured out from the list.</p> </dd>
</dl>
<p>Options:</p>
<dl> 
<dt>append_list</dt> 
<dd>Array of paths to append to the top-level links. They are used as-is, and are not part of the processing done to the &quot;paths&quot; list of paths. (see &quot;prepend_list&quot;)</dd> 
<dt>descriptions</dt> 
<dd>Optional hash of descriptions, to put next to the links. The keys of this hash are the paths.</dd> 
<dt>end_depth</dt> 
<dd>End your tree at this depth. If zero, then go all the way. By default this is set to the depth of the current_url.</dd> 
<dt>exclude_root_parent</dt> 
<dd>If this is true, then the &quot;current_parent&quot; display options are not used for the &quot;root&quot; (&quot;/&quot;) path, it isn't counted as a &quot;parent&quot; of the current_url.</dd> 
<dt>hide</dt> 
<dd>If a path matches this string, don't include it in the tree.</dd> 
<dt>hide_ext</dt> 
<dd>If a site is hiding link extensions (such as using MultiViews with Apache) you may wish to hide the extensions (while using the full URLs to check various things). (default: 0 (false))</dd> 
<dt>labels</dt> 
<dd>Hash containing replacement labels for one or more paths. If no label is given for '/' (the root path) then 'Home' will be used.</dd> 
<dt>last_subtree_head</dt> 
<dd>The string to prepend to the last lower-level tree.</dd> 
<dt>last_subtree_foot</dt> 
<dd>The string to append to the last lower-level tree.</dd> 
<dt>nohide</dt> 
<dd>If the path matches this string, it will be included even if it matches the 'hide' string.</dd> 
<dt>prefix_url</dt> 
<dd>A prefix to prepend to all the links. (default: empty string)</dd> 
<dt>prepend_list</dt> 
<dd>Array of paths to prepend to the top-level links. They are used as-is, and are not part of the processing done to the &quot;paths&quot; list of paths.</dd> 
<dt>preserve_order</dt> 
<dd>Preserve the ordering of the paths in the input list of paths; otherwise the links will be sorted alphabetically. (default: true)</dd> 
<dt>preserve_paths</dt> 
<dd>Do not extract intermediate paths or reorder the input list of paths. This speeds things up, but assumes that the input paths are complete and in good order. (default: false)</dd> 
<dt>start_depth</dt> 
<dd>Start your tree at this depth. Zero is the root, level 1 is the files/sub-folders in the root, and so on. (default: 1)</dd> 
<dt>top_level</dt> 
<dd>Decide which level is the &quot;top&quot; level. Useful when you set the start_depth to something greater than 1.</dd>
</dl> <h2>Private Functions</h2>
<p>These functions cannot be exported.</p> <h3>make_item</h3>
<p>$item = make_item( 	this_label=&gt;$label, this_link=&gt;$link, 	hide_ext=&gt;0, 	current_url=&gt;$url, current_parents=&gt;\%current_parents, 	descriptions=&gt;\%desc, format=&gt;\%format, <br/> );</p>
<p>%format = ( 	pre_desc=&gt;' ', post_desc=&gt;'', 	pre_item=&gt;'&lt;li&gt;', 	post_item=&gt;'&lt;/li&gt;' pre_active_item=&gt;'&lt;em&gt;', 	post_active_item=&gt;'&lt;/em&gt;', pre_current_parent=&gt;'&lt;em&gt;', post_current_parent=&gt;'&lt;/em&gt;', 	item_sep=&gt;&quot;\n&quot;); );</p>
<p>Format a link item.</p>
<p>See &quot;link_list&quot; for the formatting options.</p>
<dl> 
<dt>this_label</dt> 
<dd>The label of the required link. If there is no label, this uses the base-name of the last part of the link, capitalizing it and replacing underscores and dashes with spaces.</dd> 
<dt>this_link</dt> 
<dd>The URL of the required link.</dd> 
<dt>current_url</dt> 
<dd>The link to the current page. If one of the links equals this, then that is deemed to be the &quot;active&quot; link and is just displayed as a label rather than a link.</dd> 
<dt>current_parents</dt> 
<dd>URLs of the parents of the current item.</dd> 
<dt>descriptions</dt> 
<dd>Optional hash of descriptions, to put next to the links. The keys of this hash are the links (not the labels).</dd> 
<dt>defer_post_item</dt> 
<dd>Don't add the 'post_item' string if this is true. (needed for nested lists) (default: false)</dd> 
<dt>no_link</dt> 
<dd>Don't make a link for this, just a label.</dd>
</dl> <h3>make_canonical</h3>
<p>my $new_url = make_canonical($url);</p>
<p>Make a URL canonical; remove the 'index.*' and add on a needed '/' -- this assumes that directory names never have a '.' in them.</p> <h3>get_index_path</h3>
<p>my $new_url = get_index_path($url);</p>
<p>Get the &quot;index&quot; part of this path. That is, if this path is not for an index-page, then get the parent index-page path for this path. (Removes the trailing slash).</p> <h3>get_index_parent</h3>
<p>my $new_url = get_index_parent($url);</p>
<p>Get the parent of the &quot;index&quot; part of this path. (Removes the trailing slash).</p> <h3>path_depth</h3>
<p>my $depth = path_depth($url);</p>
<p>Calculate the &quot;depth&quot; of the given path.</p> <h3>link_is_active</h3>
<pre>    if (link_is_active(this_link=&gt;$link, current_url=&gt;$url))
    ...
</pre>
<p>Check if the given link is &quot;active&quot;, that is, if it matches the 'current_url'.</p> <h3>traverse_lol</h3>
<p>$links = traverse_lol(\@list_of_lists, <br/> labels=&gt;\%labels, <br/> tree_depth=&gt;$depth <br/> current_format=&gt;\%format, <br/> ... <br/> );</p>
<p>Traverse the list of lists (of urls) to produce a nested collection of links.</p>
<p>This consumes the list_of_lists!</p> <h3>extract_all_paths</h3>
<p>my @all_paths = extract_all_paths(paths=&gt;\@paths, <br/> preserve_order=&gt;0);</p>
<p>Extract all possible paths out of a list of paths. Thus, if one has</p>
<p>/foo/bar/baz.html</p>
<p>then that would make</p>
<p>/ /foo/ /foo/bar/ /foo/bar/baz.html</p>
<p>If 'preserve_order' is true, this preserves the ordering of the paths in the input list; otherwise the output paths are sorted alphabetically.</p> <h3>extract_current_parents</h3>
<pre>    my %current_parents = extract_current_parents(current_url=&gt;$url,
                                              exclude_root_parent=&gt;0);
</pre>
<p>Extract the &quot;parent&quot; paths of the current url</p>
<p>/foo/bar/baz.html</p>
<p>then that would make</p>
<p>/ /foo/ /foo/bar/</p>
<p>If 'exclude_root_parent' is true, then the '/' is excluded from the list of parents.</p> <h3>build_lol</h3>
<pre>    my @lol = build_lol(
        paths=&gt;\@paths,
        current_url=&gt;$url,
        navbar_type=&gt;'',
    );
</pre>
<p>Build a list of lists of paths, given a simple list of paths. Assumes that this list has already been filtered.</p>
<dl> 
<dt>paths</dt> 
<dd>Reference to list of paths; this is consumed.</dd>
</dl> <h3>filter_out_paths</h3>
<pre>    my @filtered_paths = filter_out_paths(
        paths=&gt;\@paths,
        current_url=&gt;$url,
        hide=&gt;$hide,
        nohide=&gt;$nohide,
        start_depth=&gt;$start_depth,
        end_depth=&gt;$end_depth,
        top_level=&gt;$top_level,
        navbar_type=&gt;'',
    );
</pre>
<p>Filter out the paths we don't want from our list of paths. Returns a list of the paths we want.</p> <h3>make_default_format</h3>
<pre>    my %default_format = make_default_format(%args);
</pre>
<p>Make the default format hash from the args. Returns a hash of format options.</p> <h3>make_extra_formats</h3>
<pre>    my %formats = make_extra_formats(%args);
</pre>
<p>Transforms the subtree_head and subtree_foot into the &quot;formats&quot; method of formatting. Returns a hash of hashes of format options.</p> <h2>REQUIRES</h2>
<pre>    Test::More
</pre> <h2>INSTALLATION</h2>
<p>To install this module, run the following commands:</p>

<pre>    perl Build.PL
    ./Build
    ./Build test
    ./Build install
</pre>
<p>Or, if you're on a platform (like DOS or Windows) that doesn't like the &quot;./&quot; notation, you can do this:</p>

<pre>   perl Build.PL
   perl Build
   perl Build test
   perl Build install
</pre>
<p>In order to install somewhere other than the default, such as in a directory under your home directory, like &quot;/home/fred/perl&quot; go</p>

<pre>   perl Build.PL --install_base /home/fred/perl
</pre>
<p>as the first step instead.</p>
<p>This will install the files underneath /home/fred/perl.</p>
<p>You will then need to make sure that you alter the PERL5LIB variable to find the modules.</p>
<p>Therefore you will need to change the PERL5LIB variable to add /home/fred/perl/lib</p>

<pre>        PERL5LIB=/home/fred/perl/lib:${PERL5LIB}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to the author.</p> <h2>AUTHOR</h2>
<pre>    Kathryn Andersen (RUBYKAT)
    perlkat AT katspace dot com
    http://www.katspace.com/tools/html_linklist/
</pre> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (c) 2006 by Kathryn Andersen</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
