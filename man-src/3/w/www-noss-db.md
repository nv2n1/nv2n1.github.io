---
title: "WWW::Noss::DB(3)"
name: "www-noss-db"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-db/"
description: "WWW::Noss::DB – noss SQLite database interface"
---

<p>WWW::Noss::DB – noss SQLite database interface</p> <h2>USAGE</h2>
<pre>  use WWW::Noss::DB;
  my $db = WWW::Noss::DB-&gt;new('path/to/database');
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::DB</b> is a module that provides an object-oriented interface to noss's SQLite feed database. This is a private module, please consult the noss manual for user documentation.</p> <h2>METHODS</h2>
<dl> 
<dt>$db = WWW::Noss::DB-&gt;new($file)</dt> 
<dd>Loads a noss database from $file or initializes it if ones does not exist, then returns a blessed <b>WWW::Noss::DB</b> object.</dd> 
<dt>$bool = $db-&gt;has_feed($feed)</dt> 
<dd>Returns true if $db has the feed $feed.</dd> 
<dt>$new = $db-&gt;load_feed($feed_conf)</dt> 
<dd>Loads the WWW::Noss::FeedConfig object $feed_conf into the database. Returns the number of new posts loaded if successful, dies on failure. <p>To commit the loaded feed, you must also call the commit() method.</p> </dd> 
<dt>\%feed = $db-&gt;feed($feed, [ %param ])</dt> 
<dd>Returns a hash ref of information about the feed $feed. $feed can either be the name of a feed or a WWW::Noss::FeedConfig object. %param is an optional hash of additional parameters. <p>&quot;\%feed&quot; will look something like this:</p>  <pre>  {
    nossname    =&gt; ...,
    nosslink    =&gt; ...,
    title       =&gt; ...,
    link        =&gt; ...,
    description =&gt; ...,
    updated     =&gt; ...,
    author        =&gt; ...,
    category    =&gt; [ ... ],
    generator   =&gt; ...,
    image        =&gt; ...,
    rights      =&gt; ...,
    skiphours   =&gt; [ ... ],
    skipdays    =&gt; [ ... ],
    posts       =&gt; ...,     # only with post_info set
    unread      =&gt; ...,     # only with post_info set
  }
    </pre> <p>The following is a list of valid fields for %param:</p> </dd>
</dl> <dl> 
<dt>post_info</dt> 
<dd>Boolean determining whether to also retrieve the total number of posts and number of unread posts. This causes feed() to be slower. Defaults to false.</dd>
</dl> 
<dl> 
<dt>@feeds = $db-&gt;<b>feeds()</b></dt> 
<dd>Returns an array of feed hash refs of each feed loaded in the database. The hash refs follow the same format as the one returned by the feed() method, minus the &quot;posts&quot; and &quot;unread&quot; fields.</dd> 
<dt>$rt = $db-&gt;del_feeds(@feeds)</dt> 
<dd>Deletes the feeds @feeds from the database. Returns 1 on success. <p>To commit the deleted feeds, you must also call the commit() method.</p> </dd> 
<dt>\%post = $db-&gt;post($feed, $post)</dt> 
<dd>Returns the hash ref &quot;\%post&quot; representing post number $post in feed $feed. $feed can be a feed name or a WWW::Noss::FeedConfig object. If $post is negative, returns the nth post from the end of the feed. <p>&quot;\%post&quot; will look something like this:</p>  <pre>  {
    nossid       =&gt; ...,
    status       =&gt; ...,
    feed         =&gt; ...,
    title        =&gt; ...,
    link         =&gt; ...,
    author       =&gt; ...,
    category     =&gt; [ ... ],
    summary      =&gt; ...,
    published    =&gt; ...,
    updated      =&gt; ...,
    uid          =&gt; ...,
    nossuid      =&gt; ...,
    displaytitle =&gt; ...,
  }
    </pre> <p>Returns &quot;undef&quot; if no matching post exists.</p> </dd> 
<dt>\%post = $db-&gt;first_unread($feed)</dt> 
<dd>Returns the first unread post in $feed. $feed can be a feed name or a WWW::Noss::FeedConfig object. &quot;\%post&quot; follows the same format as the one returned by post(). Returns &quot;undef&quot; if no unread post exists.</dd> 
<dt>$id = $db-&gt;largest_id([ @feeds ])</dt> 
<dd>Returns the largest ID in the specified feeds. If feeds is not provided, all feeds are searched.</dd> 
<dt>@posts = $db-&gt;look([ %param ])</dt> 
<dd>Returns a list of posts matching the parameters specified in %param. If no parameters are provided, returns a list of every post in the database. <p>The following are a list of valid fields to %param:</p> </dd>
</dl> <dl> 
<dt>title</dt> 
<dd>Only return posts whose titles match the given regex.</dd> 
<dt>feeds</dt> 
<dd>Only return posts that are in the feeds of the given array ref.</dd> 
<dt>status</dt> 
<dd>Only return posts that are of the given status. Can either be 'read' or 'unread'.</dd> 
<dt>tags</dt> 
<dd>Only return posts containing the tags specified by the given array ref.</dd> 
<dt>content</dt> 
<dd>Only return posts whose content match all regexes in the given array ref.</dd> 
<dt>order</dt> 
<dd>How look() should order the returned posts. The following are valid values:</dd>
</dl> <dl> 
<dt>feed</dt> 
<dd>Order by feed alphabetically.</dd> 
<dt>title</dt> 
<dd>Order by post title alphabetically.</dd> 
<dt>date</dt> 
<dd>Order by post date.</dd>
</dl> 
<dl> 
<dt>reverse</dt> 
<dd>Return the post list in reverse order.</dd> 
<dt>limit</dt> 
<dd>Limit the number of posts that are selected. If equal to or less than 0, there is no limit. Default is 0 (no limit).</dd> 
<dt>callback</dt> 
<dd>Subroutine reference to a callback to call on each post reference. The post reference is available via the @_ array. When this option is set, &quot;look&quot; will return the number of posts processed instead of the post list.</dd>
</dl> 
<dl> 
<dt>$num = $db-&gt;mark($mark, $feed, @post)</dt> 
<dd>Mark the posts @post in feed $feed as $mark. Returns the number of posts updated. $feed can be either a feed name or WWW::Noss::FeedConfig object. $mark can either be 'read' or 'unread'. @post is a list of post IDs to update. If @post is empty, all posts in $feed are updated. <p>To commit the updated posts, you must also call the commit() method.</p> </dd> 
<dt>$bool = $db-&gt;skip($feed)</dt> 
<dd>Check whether you are supposed to skip updating $feed right now. $feed can either be a feed name or WWW::Noss::FeedConfig object. &quot;undef&quot; is returned if $feed does not exist.</dd> 
<dt>$db-&gt;<b>vacuum()</b></dt> 
<dd>Runs the &quot;VACUUM&quot; <b><a href="/docs/linux/man/1-sqlite3/">sqlite3</a></b>(1) command on the database, which frees up any unused space within the database and reduces its total size.</dd> 
<dt>$db-&gt;<b>commit()</b></dt> 
<dd>Commits database updates to the local database. Should be ran after running any method that modifies the database.</dd> 
<dt>$db-&gt;<b>finish()</b></dt> 
<dd>Closes the connection to the local database. Is automatically called when a <b>WWW::Noss::DB</b> object is destroyed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>WWW::Noss::FeedConfig, noss, <b><a href="/docs/linux/man/1-sqlite3/">sqlite3</a></b>(1)</p>
