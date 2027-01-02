---
title: "noss(1)"
name: "noss"
section: "1"
letter: "n"
url: "/docs/linux/man/1-noss/"
description: "noss – RSS/Atom feed reader and aggregator"
---

<p>noss – RSS/Atom feed reader and aggregator</p> <h2>SYNOPSIS</h2>
<p>noss command syntax:</p><pre><code>  noss &lt;command&gt; [options] [arguments]</code></pre><p>Commands:</p><pre><code>  update    Fetch and reload feeds
  reload    Reload cached feeds
  read      Read post in pager
  open      Open feed or post URL in browser
  cat       Print post to stdout
  list      List and filter posts
  unread    List unread posts
  mark      Mark posts as read or unread
  post      View post information
  feeds     List feeds
  groups    List feed groups
  clean     Clean up obsolete files and data
  export    Export feed list as OPML
  import    Import feed list from OPML
  help      View documentation for a noss command</code></pre><p>Global options:</p><pre><code>  -c|--config=&lt;file&gt;       Specify path to configuration file
  -D|--data=&lt;dir&gt;          Specify path to data directory
  -f|--feeds=&lt;file&gt;        Specify path to feeds file
  -z|--time-format=&lt;fmt&gt;   Specify default strftime format for time strings
  -a|--autoclean[=1|0]     Toggle autoclean
  -h|--help      Print usage message
  -v|--version   Print version and copyright information</code></pre><h2>DESCRIPTION</h2>
<p><b>noss</b> is a command-line program for aggregating and reading RSS/Atom feeds. <b>noss</b> can fetch feed updates, list posts, read posts from the command-line, open posts in a browser, and much more.</p>
<p><b>noss</b> works by storing feed and post information in a local database, and the user interacts with the database by supplying commands to <b>noss</b>.</p>
<p><b>noss</b> requires a feed list in order for it to function. A feed list is supplied to <b>noss</b> via a feeds file, a file that contains a list of feeds and any special configuration to use for those feeds. The format of this file is documented in the subequent &quot;Feeds File&quot; section of this manual. Once a list of feeds is supplied to <b>noss</b> through the feeds file, the feeds can then be fetched and loaded into its database via the &quot;update&quot; command.</p>
<p>In order for <b>noss</b> to read posts, it must be able to uniquely identify and distinguish posts from each other. Posts in <b>noss</b> are identified via two pieces of information: the name of the feed they're in and their unique ID within that feed. When reading a post, like with either the &quot;read&quot; or &quot;open&quot; command, you would typically supply the command with the feed name and post ID to refer to that specific post.</p>

<pre>  # Read post #1 in the PlanetDebian feed
  noss read PlanetDebian 1
</pre>
<p>To determine the feed and ID of a post, the &quot;list&quot; command can be used to query the post database for a list of posts that conform to whatever search parameters are provided (like title containing a string, content matching a regex, being tagged with a specific tag, etc.). The &quot;post&quot; command can also be used to query more detailed post information than the &quot;list&quot; command provides for a specific post. Consult the documentation for the &quot;list&quot; and &quot;post&quot; commands in the &quot;COMMANDS&quot; section of this manual.</p>
<p>So basically, the typical usage of <b>noss</b> would involve managing your feed list from the feeds file, using the &quot;update&quot; command to fetch feed updates, using the &quot;list&quot; command to see what posts are available, and then using &quot;read&quot; or &quot;open&quot; commands for actually reading posts.</p>

<pre>  # Add your feeds
  vim ~/.config/noss/noss.feeds
  # Fetch and update feed updates
  noss update
  # Look to see what posts you have
  noss list
  # ...or only check for unread ones
  noss unread
  # And then actually reading a post
  noss read whatever 12
</pre>
<p>The &quot;COMMANDS&quot; section of this manual documents the complete list of commands and any options that are available to them.</p>
<p><b>noss</b> can also have its behavior modified through a configuration file, whose format is documented in the &quot;CONFIGURATION&quot; section of this manual.</p> <h3>Feeds File</h3>
<p>As previously mentioned, <b>noss</b> reads its feed list from a feeds file. The feeds file is a JSON file that contains a list of feeds, feed groups, and feed configurations for <b>noss</b> to use. <b>noss</b> uses a special JSON format that supports comments and trailing commas, so that it can be better suited as a configuration file format. Comments start with a hash (&quot;#&quot;) sign, are terminated by the end of a line, and can be placed anywhere where JSON allows whitespace.</p>
<p><b>noss</b> will look for a feeds file in the following locations:</p>
<dl> 
<dt>Path specified by the &quot;-f&quot;|&quot;--feeds&quot; option</dt> 
 
<dt><i>$NOSS_FEEDS</i><i></i></dt> 
 
<dt><i>$XDG_CONFIG_HOME</i><i>/noss/noss.feeds</i></dt> 
 
<dt><i>$XDG_CONFIG_HOME</i><i>/noss.feeds</i></dt> 
 
<dt><i>~/.config/noss/noss.feeds</i></dt> 
 
<dt><i>~/.config/noss.feeds</i></dt> 
 
<dt><i>~/.noss.feeds</i></dt> 

</dl>
<p>The feeds file can have three different fields: &quot;feeds&quot;, &quot;groups&quot;, and &quot;default&quot;. The only required field is the &quot;feeds&quot; field.</p>
<p><i>feeds</i></p>
<p>The &quot;feeds&quot; field is a key-value map of feed names and their configuration. Feed names can only contain alphanumeric/underscore characters, and must not be the name of another feed or group. The feed can either be mapped to a URL string of the feed it represents or a key-value map of configuration parameters for the feed. The former has the benefit of better readability but lacks the ability to have its configuration fine-tuned. The latter can have fine-tuned configuration but may look more cluttered than the former.</p>

<pre>  {
    &quot;feeds&quot;: {
      # Just the URL, no specific configuration
      &quot;feed1&quot;: &quot;https://phonysite.com/feed1.rss&quot;,
      # Key-value map allows for fine-tuned configuration
      &quot;feed2&quot;: {
        &quot;feed&quot;: &quot;https://phonysite.com/feed2.rss&quot;,
        &quot;limit&quot;: 100,
        &quot;autoread&quot;: false,
      },
    }, # yes, you can have trailing commas :-)
  # yes, you can have comments, too!
  }
</pre>
<p>When using the latter-style key-value map syntax for a feed, the only required field is the &quot;feed&quot; field, which must store the feed's URL. Additional fields, which are listed below, can be set to provide the previously mentioned fine-tuned configuration.</p>
<dl> 
<dt>&quot;<b>limit</b>&quot;: <i>integar</i></dt> 
<dd>Specify a limit to the number of posts a feed can contain. If a feed exceeds the limit, <b>noss</b> will discard older posts to fit into that limit. By default, there is no limit to the number of posts a feed can contain.</dd> 
<dt>&quot;<b>respect_skip</b>&quot;: <i>bool</i></dt> 
<dd>Specify whether to respect the &quot;skipDays&quot; and &quot;skipHours&quot; fields in RSS feeds, which tells feed aggregators to skip updating feeds on certain hours or days. This is enabled by default, and is recommended to not be disabled.</dd> 
<dt>&quot;<b>include_title</b>&quot;: &quot;<i>target</i>&quot; | [ &quot;<i>target</i>&quot;, ... ]</dt> 
 
<dt>&quot;<b>exclude_title</b>&quot;: &quot;<i>target</i>&quot; | [ &quot;<i>target</i>&quot;, ... ]</dt> 
<dd>Specify a target string or list of target strings a post title must include or not include in order to not be filtered out by <b>noss</b> during aggregation. A <i>target</i> string can either be a literal string that a post title must include/exclude, or a Perl regex (signified by a leading and trailing forward slash character) that a title must match/not match.</dd> 
<dt>&quot;<b>include_content</b>&quot;: &quot;<i>target</i>&quot; | [ &quot;<i>target</i>&quot;, ... ]</dt> 
 
<dt>&quot;<b>exclude_content</b>&quot;: &quot;<i>target</i>&quot; | [ &quot;<i>target</i>&quot;, ... ]</dt> 
<dd>Similar to the &quot;include_title&quot; and &quot;exclude_title&quot; parameters, except for a post's content instead of its title.</dd> 
<dt>&quot;<b>include_tags</b>&quot;: &quot;<i>tag</i>&quot; | [ &quot;<i>tag</i>&quot;, ... ]</dt> 
 
<dt>&quot;<b>exclude_tags</b>&quot;: &quot;<i>tag</i>&quot; | [ &quot;<i>tag</i>&quot;, ... ]</dt> 
<dd>Specify a tag or list of tags that a post must be tagged with or without in order to not be filtered out by <b>noss</b> during aggregation.</dd> 
<dt>&quot;<b>autoread</b>&quot;: <i>bool</i></dt> 
<dd>Specify whether new posts from this feed should automatically be marked as &quot;read&quot; or not. Defaults to &quot;false&quot;.</dd> 
<dt>&quot;<b>default_update</b>&quot;: <i>bool</i></dt> 
<dd>Specify whether this feed should be included in a default update or not (&quot;update&quot; when ran with no arguments). Defaults to &quot;true&quot;.</dd> 
<dt>&quot;<b>hidden</b>&quot;: <i>bool</i></dt> 
<dd>Specify whether this feed should be omitted from the &quot;list&quot; command's default listing (the list shown when ran with no arguments). Defaults to &quot;false&quot;.</dd>
</dl>
<p>A feed's specific configuration takes priority over the configuration it may inherit from the &quot;default&quot; field or any groups it may be a part of.</p>
<p><b>noss</b> uses <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) for fetching feeds, so generally any URL that is acceptable for <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) will be acceptable for <b>noss</b>. There are two unique types of URLs that <b>noss</b> will process in a special way.</p>
<dl> 
<dt>file://<i>/path/to/file</i></dt> 
<dd>A URL that starts with the &quot;file://&quot; protocol will be interpreted as a local file which <b>noss</b> will copy over to its feed cache and load instead of fetching remotely via <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1).  <pre>  # Use the contents of &quot;/home/sam/feeds/feed.rss&quot; as a feed
  &quot;file_feed&quot;: &quot;file:///home/sam/feeds/feed.rss&quot;
    </pre> </dd> 
<dt>shell://<i>command</i></dt> 
<dd>A URL that starts with the &quot;shell://&quot; protocol will be interpreted as a shell command which <b>noss</b> will execute and capture the output of, then use that output as the contents of the feed.  <pre>  # Use the output of the &quot;cat feed.rss&quot; command as a feed
  &quot;shell_feed&quot;: &quot;shell://cat feed.rss&quot;
    </pre> </dd>
</dl>
<p><i>groups</i></p>
<p>&quot;groups&quot; is a key-value map of group names and their configuration. Feed groups in <b>noss</b> serve two purposes: 1) to provide a way to logically group multiple feeds together, and 2) provide a way to &quot;share&quot; a common configuration between multiple different feeds.</p>
<p>Just like with feeds, group names can only contain alphanumeric/underscore characters and cannot be the same name as any other group or feed. A group can either be defined by a list of feed names with no special configuration, purely acting as a logical collection of feeds, or a key-value map of feed configuration parameters with a feed list stored in the &quot;feeds&quot; field of the map. The same options listed above for a feed's configuration in the &quot;feeds&quot; field can be used for a group's configuration.</p>

<pre>  {
    &quot;groups&quot;: {
      # purely logical feed grouping, no special configuration
      &quot;group1&quot;: [ &quot;f1&quot;, &quot;f2&quot;, &quot;f3&quot; ],
      # each feed will inherit group2's configuration
      &quot;group2&quot;: {
        &quot;feeds&quot;: [ &quot;f2&quot;, &quot;f4&quot;, &quot;f6&quot; ],
        &quot;limit&quot;: 100,
        &quot;autoread&quot;: false,
      },
    },
    &quot;feeds&quot;: {
      ...
    },
  }
</pre>
<p>Feeds are also allowed to be a part of multiple different groups. If a feed is a part of multiple different groups that try to configure the same parameter, <b>noss</b> will try to resolve the conflict by picking the most &quot;non-default&quot; option available. Group configurations take priority over the &quot;default&quot; field but are overridden by a feed's own configuration.</p>
<p><i>default</i></p>
<p>The &quot;default&quot; field is a special feed group that every feed is a part of. Any configuration in the &quot;default&quot; feed will used by every feed and group (unless their configuration overrides the default's). The same configuration options available to a feed and group are available to &quot;default&quot;.</p>

<pre>  {
    # All feeds have a limit of 100 posts and must contain 'foo' in their
    # titles.
    &quot;default&quot;: {
      &quot;limit&quot;: 100,
      &quot;include_title&quot;: [ &quot;/foo/&quot; ],
    },
    ..
  }
</pre> <h2>COMMANDS</h2> <h3>update</h3>
<pre>  noss update [feed|group] ...
</pre>
<p>Fetch and reload feeds. Whenever a new feed is added to <b>noss</b>'s feed list, this command can be used to load it into <b>noss</b>'s database.</p>
<p>If no specific feeds or groups are specified, all feeds are updated.</p>
<p><b>update</b> has the following options:</p>
<dl> 
<dt><b>--new-only</b></dt> 
<dd>Only update feeds that are not present in the database.</dd> 
<dt><b>--non-defaults</b></dt> 
<dd>When running <b>update</b> with no arguments, update all feeds, even those that are configured to not be updated by default.</dd> 
<dt><b>--downloads</b>=<i>num</i></dt> 
<dd>Specify number of parallel downloads to perform. Default amount is 10. <p>Can also be configured via the &quot;downloads&quot; configuration field.</p> </dd> 
<dt><b>--unconditional</b></dt> 
<dd>Unconditionally download feeds, even if they have not been modified since the last update. This option should be used with caution, as performing unconditional downloads is wasteful on feed servers and considered bad practice.</dd> 
<dt><b>--hard</b></dt> 
<dd>Force <b>noss</b> to do a hard update on the updated feeds. A hard update means that <b>noss</b> will delete all of a feed's previous data prior to updating, meaning data like the read/unread status of a post are lost. This option implies &quot;--unconditional&quot;.</dd> 
<dt><b>--limit-rate</b>=<i>speed</i></dt> 
<dd>Specify the maximum transfer rate for downloads. Speeds are measured in bytes/second, unless a suffix is appended. &quot;k&quot;/&quot;K&quot;, &quot;m&quot;/&quot;M&quot;, and &quot;g&quot;/&quot;G&quot; correspond to kilobytes, megabytes, and gigabytes respectively. <p>Can also be configured via the &quot;limit_rate&quot; configuration field.</p> </dd> 
<dt><b>--user-agent</b>=<i>agent</i></dt> 
<dd>Specify the string to use as the user-agent string. <p>Can also be configured via the &quot;user_agent&quot; configuration field.</p> </dd> 
<dt><b>--timeout</b>=<i>fractional second</i></dt> 
<dd>Specify the maximum number of seconds a transfer is allowed to take. <p>Can also be configured via the &quot;timeout&quot; configuration field.</p> </dd> 
<dt><b>--proxy</b>=[<i>protocol</i>://]<i>host</i>[:<i>port</i>]</dt> 
<dd>Specify the proxy server to use. If a protocol is not specified, defaults as a &quot;http://&quot; proxy. If no port number is specified, defaults to 1000. <p>Can also be configured via the &quot;proxy&quot; configuration field.</p> </dd> 
<dt><b>--proxy-user</b>=<i>user</i>:<i>password</i></dt> 
<dd>Specify the username and password to use for proxy authentication. <p>Can also be configured via the &quot;proxy_user&quot; configuration field.</p> </dd>
</dl> <h3>reload</h3>
<pre>  noss reload [feed|group] ...
</pre>
<p>Reload cached feeds. Useful for when you make changes to a feed's configuration and want <b>noss</b> to recognize the changes. If no feeds are specified, reloads all cached feeds.</p>
<p><b>reload</b> has the following options:</p>
<dl> 
<dt><b>--hard</b></dt> 
<dd>Forces <b>noss</b> to do a hard reload on the updated feeds. A hard reload means that <b>noss</b> will delete a feed's data prior to performing the reload, resulting in data like posts' read/unread statuses are lost.</dd>
</dl> <h3>read</h3>
<pre>  noss read &lt;feed&gt; [post]
</pre>
<p>Read the specified post's contents from the specified feed via a pager. If no specific post is provided, the latest unread post in the feed is selected. A negative post ID can be specified to look for a post relative to end of the feed instead of the beginning.</p>
<p><b>read</b> has the following options:</p>
<dl> 
<dt><b>--pager</b>=<i>command</i></dt> 
<dd>Use the specified command as the pager for reading the post's contents. Defaults to <b><a href="/docs/linux/man/1-less/">less</a></b>(1) on Unix systems and <b><a href="/docs/linux/man/1-more/">more</a></b>(1) on Windows systems. <p>Can also be configured via the &quot;PAGER&quot; environment variable and &quot;pager&quot; configuration field.</p> </dd> 
<dt><b>--no-mark</b></dt> 
<dd>Do not mark post as read.</dd> 
<dt><b>--stdout</b></dt> 
<dd>Instead of reading post via a pager, write the post's formatted contents to <i>stdout</i>.</dd> 
<dt><b>--read-format</b>=<i>fmt</i></dt> 
<dd>Specify the format for the post's HTML contents that <b>noss</b> will format when reading. <i>fmt</i> is a string that consists of formatting codes which will be substituted by <b>noss</b> for whatever information the code represents. A formatting code starts with a percentage sign, followed by an optional integar specifying the pad width, and a character signifying what the code is actually formatting. If the pad width is negative, the text will be left-justified. See also the &quot;read_format&quot; configuration option. <p>The format string can use the following formatting codes:</p> </dd>
</dl> <dl> 
<dt>%%</dt> 
<dd>A percentage sign.</dd> 
<dt>%f</dt> 
<dd>The name of the feed the post is in.</dd> 
<dt>%i</dt> 
<dd>The ID of the post.</dd> 
<dt>%t</dt> 
<dd>The title of the post.</dd> 
<dt>%u</dt> 
<dd>The URL of the post.</dd> 
<dt>%a</dt> 
<dd>The name of the author of the post.</dd> 
<dt>%c</dt> 
<dd>The list of categories the post is tagged under.</dd> 
<dt>%s</dt> 
<dd>A single character signifying the post's read status (&quot;r&quot; for read, &quot;U&quot; for unread).</dd> 
<dt>%S</dt> 
<dd>The post's read status, &quot;read&quot; or &quot;unread&quot;.</dd> 
<dt>%P</dt> 
<dd>The HTML contents of the post.</dd> 
<dt>%C</dt> 
<dd>The date of the post in the preferred date/time representation of the current locale.</dd> 
<dt>%d</dt> 
<dd>The post's day of the month as a decimal number (range 01 to 31).</dd> 
<dt>%w</dt> 
<dd>The post's abbreviated day of the week according to the current locale.</dd> 
<dt>%W</dt> 
<dd>The post's full day of the week according to the current locale.</dd> 
<dt>%m</dt> 
<dd>The post's abbreviated month name according to the current locale.</dd> 
<dt>%M</dt> 
<dd>The post's full month name according to the current locale.</dd> 
<dt>%n</dt> 
<dd>THe post's month as a decimal number (range 01 to 12).</dd> 
<dt>%y</dt> 
<dd>The post's year in two-digit form (range 00 to 99).</dd> 
<dt>%Y</dt> 
<dd>The post's full year.</dd> 
<dt>%z</dt> 
<dd>The post's time formatted according to the &quot;--time-format&quot; option or &quot;time_format&quot; configuration field.</dd>
</dl> 
<dl> 
<dt><b>--width</b>=<i>width</i></dt> 
<dd>Specify the line width to use for the formatted text output. Defaults to 80. See also the &quot;line_width&quot; configuration field.</dd> 
<dt><b>--html</b></dt> 
<dd>Instead of reading the formatted contents of a post, read its unformatted HTML contents.</dd>
</dl> <h3>cat</h3>
<pre>  noss cat &lt;feed&gt; [post]
</pre>
<p>Prints the specified post to <i>stdout</i>. This command is basically just an alias to &quot;read --stdout&quot;. If no post is specified, prints the latest unread post.</p>
<p>This command has the same options as the &quot;read&quot; command.</p> <h3>open</h3>
<pre>  noss open &lt;feed&gt; &lt;post&gt;
  noss open &lt;feed&gt;
</pre>
<p>Open the URL of the specified feed or post in a web browser. Like with the &quot;read&quot; and &quot;cat&quot; commands, a negative post ID can be specified to look for a post relative to the end of a feed.</p>
<p>&quot;open&quot; has the following options:</p>
<dl> 
<dt><b>--browser</b>=<i>command</i></dt> 
<dd>Use the specified command as the browser to use for opening the URL. Defaults to <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1). <p>Can also be configured via the &quot;BROWSER&quot; environment variable and &quot;browser&quot; configuration field.</p> </dd> 
<dt><b>--no-mark</b></dt> 
<dd>Do not mark post as read.</dd>
</dl> <h3>list</h3>
<pre>  noss list [feed|group] ...
</pre>
<p>List posts from specified feeds. When listing posts, <b>noss</b> displays the post's read status, the name of the feed the post is a part of, the post's ID, and the title of the post. Each post is listed on a single line, which should make it easy to process in a pipeline.</p>
<p>If no feeds or groups are specified, all feeds are searched.</p>
<p><b>list</b> has the following options:</p>
<dl> 
<dt><b>--title</b>=<i>target</i></dt> 
<dd>Only list posts containing the specified target string in their title. If the string starts and ends with a forward slash (&quot;/&quot;), <b>list</b> will interpret it as a Perl regex and search for posts whose titles match the given regex.</dd> 
<dt><b>--tag</b>=<i>tag</i></dt> 
<dd>Only list posts tagged with the specified tag. This option can be used multiple times to specify multiple different tags.</dd> 
<dt><b>--status</b>=<i>status</i></dt> 
<dd>Only list posts marked with the specified status. Valid values are &quot;read&quot; and &quot;unread&quot;.</dd> 
<dt><b>--content</b>=<i>target</i></dt> 
<dd>Only list posts containing the specified target string in their HTML content. If the string starts and ends with a forward slash (&quot;/&quot;), <b>list</b> will interpret it as a Perl regex and search for posts that match the given regex. This option can be used multiple times to specify multiple different targets.</dd> 
<dt><b>--sort</b>=<i>method</i></dt> 
<dd>Sort post list by the given method. The following are valid methods:</dd>
</dl> <dl> 
<dt>date</dt> 
<dd>Sort posts by date (default).</dd> 
<dt>feed</dt> 
<dd>Sort posts by feed.</dd> 
<dt>title</dt> 
<dd>Sort posts by title.</dd>
</dl> <p>This option can also be configured via the &quot;sort&quot; configuration field.</p> <dl> 
<dt><b>--reverse</b></dt> 
<dd>Print the post list in reverse order.</dd> 
<dt><b>--list-limit</b>=<i>limit</i></dt> 
<dd>Only list the first <i>limit</i> posts. When used with the &quot;--reverse&quot; option, shows the last <i>limit</i> posts. If <i>limit</i> is less than or equal to 0, there is no limit. By default, there is no limit. This option can also be configured via the &quot;list_limit&quot; configuration field.</dd> 
<dt><b>--hidden</b></dt> 
<dd>Show hidden feeds when using &quot;list&quot; with no arguments.</dd> 
<dt><b>--list-format</b>=<i>fmt</i></dt> 
<dd>Print post information using the specified format. This option works just like the &quot;--read-format&quot; option in the &quot;read&quot; command. Consult its documentation for how formatting works and list of valid formatting codes.</dd>
</dl> <h3>unread</h3>
<pre>  noss unread [feed|group] ...
</pre>
<p>Similar to the list command, except only shows unread posts.</p>
<p>This command has the same options as the list command.</p> <h3>mark</h3>
<pre>  noss mark &lt;status&gt; &lt;feed|group&gt; [posts] ...
  noss mark --all &lt;status&gt;
</pre>
<p>Mark the given posts in the specified feeds as &quot;read&quot; or &quot;unread&quot;.</p>
<p><i>posts</i> is a list of post IDs to mark as read. If a post argument is a range (&quot;<i>from</i>-<i>to</i>&quot;), then each post in that range is marked. <i>posts</i> can only be specified when marking posts in individual feeds, not when marking groups of feeds.</p>
<p>This command has the following options:</p>
<dl> 
<dt><b>--all</b></dt> 
<dd>Mark all posts in every feed as read or unread.</dd>
</dl> <h3>post</h3>
<pre>  noss post &lt;feed&gt; &lt;post&gt;
</pre>
<p>View the post information for the specified post.</p>
<p>This command has the following options:</p>
<dl> 
<dt><b>--post-format</b>=<i>fmt</i></dt> 
<dd>Specify the format to use for printing post information. Consult the documentation for the read command's &quot;--read-format&quot; option for information on how formatting works and a list of valid formatting codes.</dd>
</dl> <h3>feeds</h3>
<pre>   noss feeds [feed|group] ...
</pre>
<p>View feed information for specified feeds and/or groups. If no feeds are specified, prints information for all feeds.</p>
<p>This command has the following options:</p>
<dl> 
<dt><b>--brief</b></dt> 
<dd>Only print feed names, not additional feed info.</dd> 
<dt><b>--feeds-format</b>=<i>fmt</i></dt> 
<dd>Specify the format to use for printing feed information. Consult the documentation for the read command's &quot;--read-format&quot; option for information on how format strings are processed. <p>The following format codes are available:</p> </dd>
</dl> <dl> 
<dt>%%</dt> 
<dd>A percentage sign.</dd> 
<dt>%f</dt> 
<dd>The feed's name.</dd> 
<dt>%l</dt> 
<dd>The feed's link.</dd> 
<dt>%t</dt> 
<dd>The feed's title</dd> 
<dt>%u</dt> 
<dd>The feed's homepage.</dd> 
<dt>%e</dt> 
<dd>The feed's description.</dd> 
<dt>%a</dt> 
<dd>The feed's author.</dd> 
<dt>%c</dt> 
<dd>The feed's tags.</dd> 
<dt>%p</dt> 
<dd>The number of posts in the feed.</dd> 
<dt>%r</dt> 
<dd>The number of read posts in the feed.</dd> 
<dt>%U</dt> 
<dd>The number of unread posts in the feed.</dd> 
<dt>%C</dt> 
 
<dt>%d</dt> 
 
<dt>%w</dt> 
 
<dt>%W</dt> 
 
<dt>%m</dt> 
 
<dt>%M</dt> 
 
<dt>%n</dt> 
 
<dt>%y</dt> 
 
<dt>%Y</dt> 
 
<dt>%z</dt> 
<dd>The same as their post formatting counterparts.</dd>
</dl>  <h3>groups</h3>
<pre>  noss groups [groups] ...
</pre>
<p>View group information. If no groups are specified, prints information for all groups.</p>
<p>This command has the following options:</p>
<dl> 
<dt><b>--brief</b></dt> 
<dd>Only print group names, not additional group info.</dd>
</dl> <h3>clean</h3>
<pre>  noss clean
</pre>
<p>Cleans up obsolete cache files and database data.</p>
<p>This command has no unique options.</p> <h3>export</h3>
<pre>  noss export [opml]
</pre>
<p>Export feed list as an OPML file for transferring feed data to another feed reader. If no output file is specified, the OPML will be written directly to <i>stdout</i>.</p>
<p>This command has the following options:</p>
<dl> 
<dt><b>--no-groups</b></dt> 
<dd>Do not try to generate feed group structures in the exported OPML.</dd> 
<dt><b>--export-special</b></dt> 
<dd>By default, <b>export</b> does not export feeds that use special <b>noss</b>-specific URLs like &quot;shell://&quot; or &quot;file://&quot; feeds. This option disables that behavior.</dd>
</dl> <h3>import</h3>
<pre>  noss import &lt;opml&gt; [json]
</pre>
<p>Import feed list from an OPML file. Will write the feed list as a JSON file which can be used by <b>noss</b>. Writes the feed file to <i>json</i> if specified, otherwise writes it directly to <i>stdout</i>.</p>
<p>This command has the following options:</p>
<dl> 
<dt><b>--no-groups</b></dt> 
<dd>Do no try to import feed groups from the OPML.</dd>
</dl> <h3>help</h3>
<pre>  noss help [command]
</pre>
<p>Print documentation for the specified command. If no command is specified, the <b>noss</b> manual will be printed instead.</p>
<p>This command has no unique options.</p> <h2>GLOBAL OPTIONS</h2>
<p>These options can be used with any command.</p>
<dl> 
<dt><b>-c</b>|<b>--config</b>=<i>file</i></dt> 
<dd>Specify path to the <b>noss</b> configuration file.</dd> 
<dt><b>-D</b>|<b>--data</b>=<i>dir</i></dt> 
<dd>Specify path to the <b>noss</b> data directory. The data directory is the directory where <b>noss</b> stores data like its feed database and feed cache.</dd> 
<dt><b>-f</b>|<b>--feeds</b>=<i>file</i></dt> 
<dd>Specify path to the <b>noss</b> feeds file.</dd> 
<dt><b>-A</b>|<b>--autoclean</b>[=<i>0</i>|<i>1</i>]</dt> 
<dd>Toggle whether <b>noss</b> should automatically run the &quot;clean&quot; command after any operation. 0 disables autoclean, 1 enables it. Giving no argument is the equivalent to enabling autoclean. This command helps with automatically freeing up unused space at the cost of a slight performance penalty. By default, autoclean is disabled. This option can also be configured via the &quot;autoclean&quot; configuration field.</dd> 
<dt><b>-z</b>|<b>--time-format</b>=<i>fmt</i></dt> 
<dd>Specify the time format to use for the %z formatting code. <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) is used to perform the time formatting, so consult its manual for writing a format string. See also the &quot;time_format&quot; configuration field. <p>%z is the default formatting code used by the &quot;feed&quot; and &quot;post&quot; commands, so this option will also affect their output.</p> <p>If this option is not set, %z will default to the %c <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) formatting code.</p> </dd> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Print <b>noss</b>'s usage message and exit.</dd> 
<dt><b>-v</b>|<b>--version</b></dt> 
<dd>Print <b>noss</b>'s version and copyright info, then exit.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>noss</b> can have its behavior configured by writing it a configuration file. A <b>noss</b> configuration file is a JSON file that supports the same extensions as the feeds file (comments and trailing commas).</p>
<p><b>noss</b> will look for a configuration file in the following locations:</p>
<dl> 
<dt>Path specified by the &quot;-c&quot;|&quot;--config&quot; option</dt> 
 
<dt><i>$NOSS_CONFIG</i><i></i></dt> 
 
<dt><i>$XDG_CONFIG_HOME</i><i>/noss/noss.conf</i></dt> 
 
<dt><i>$XDG_CONFIG_HOME</i><i>/noss.conf</i></dt> 
 
<dt><i>~/.config/noss/noss.conf</i></dt> 
 
<dt><i>~/.config/noss.conf</i></dt> 
 
<dt><i>~/.noss.conf</i></dt> 

</dl>
<p>A <b>noss</b> configuration file can contain the following fields:</p>
<dl> 
<dt>&quot;<b>feeds</b>&quot;: &quot;<i>path</i>&quot;</dt> 
<dd>Path to feeds file. See also the &quot;-f&quot;|&quot;--feeds&quot; option.</dd> 
<dt>&quot;<b>data</b>&quot;: &quot;<i>dir</i>&quot;</dt> 
<dd>Path to use for the data directory. See also the &quot;-D&quot;|&quot;--data&quot; option.</dd> 
<dt>&quot;<b>downloads</b>&quot;: <i>integar</i></dt> 
<dd>Number of parallel downloads to perform when fetching feeds for the &quot;update&quot; command. See also the &quot;update&quot; command's &quot;--downloads&quot; option.</dd> 
<dt>&quot;<b>limit_rate</b>&quot;: &quot;<i>speed</i>&quot;</dt> 
<dd>The maximum transfer rate for downloads. <i>speed</i> follows the same format as the speed given to the &quot;--limit-rate&quot; option.</dd> 
<dt>&quot;<b>user_agent</b>&quot;: &quot;<i>agent</i>&quot;</dt> 
<dd>The string to use as user-agent string for downloads. See also the &quot;update&quot; command's &quot;--user-agent&quot; option.</dd> 
<dt>&quot;<b>timeout</b>&quot;: <i>fractional second</i></dt> 
<dd>The maximum number of seconds a transfer is allowed to take. See also the &quot;update&quot; command's &quot;--timeout&quot; option.</dd> 
<dt>&quot;<b>proxy</b>&quot;: &quot;[<i>protocol://</i>]<i>host</i>[:<i>port</i>]&quot;</dt> 
<dd>The proxy server to use for performing downloads. The proxy host string follows the same format as one used in the &quot;update&quot; command's &quot;--proxy&quot; option.</dd> 
<dt>&quot;<b>proxy_user</b>&quot;: &quot;<i>user</i>:<i>password</i>&quot;</dt> 
<dd>The username and password to use for proxy authentication. Follows the same format as the one used in the &quot;update&quot; command's &quot;--proxy-user&quot; option.</dd> 
<dt>&quot;<b>pager</b>&quot;: &quot;<i>command</i>&quot;</dt> 
<dd>The command to use for reading posts via the &quot;read&quot; command. See also the &quot;read&quot; command's &quot;--pager&quot; option.</dd> 
<dt>&quot;<b>browser</b>&quot;: &quot;<i>command</i>&quot;</dt> 
<dd>The command to use for opening URLs.</dd> 
<dt>&quot;<b>sort</b>&quot;: &quot;<i>method</i>&quot;</dt> 
<dd>How you would like the &quot;list&quot; command to sort posts. Valid methods are &quot;date&quot;, &quot;feed&quot;, and &quot;title&quot;. See also the &quot;list&quot; command's &quot;--sort&quot; option.</dd> 
<dt>&quot;<b>list_limit</b>&quot;: <i>limit</i></dt> 
<dd>Limit the number of posts that are listed with the &quot;list&quot; command. If <i>limit</i> is less than or equal to 0, there is no limit. See also the &quot;list&quot; command's &quot;--list-limit&quot; option.</dd> 
<dt>&quot;<b>line_width</b>&quot;: <i>width</i></dt> 
<dd>The line width to use for the formatted text output of the &quot;read&quot; command. See also the &quot;read&quot; command's &quot;--width&quot; option.</dd> 
<dt>&quot;<b>read_format</b>&quot;: &quot;<i>fmt</i>&quot;</dt> 
<dd>The format to use for the HTML contents of a post that <b>noss</b> will format for the &quot;read&quot; command. See the documentation for the &quot;read&quot; command's &quot;--read-format&quot; option for more information on the details of how text formatting works.</dd> 
<dt>&quot;<b>list_format</b>&quot;: &quot;<i>fmt</i>&quot;</dt> 
<dd>The format to use for posts in the &quot;list&quot; command. See also the &quot;list&quot; command's &quot;--list-format&quot; option.</dd> 
<dt>&quot;<b>post_format</b>&quot;: &quot;<i>fmt</i>&quot;</dt> 
<dd>The format to use for the post information printed in the &quot;post&quot; command. See also the &quot;post&quot; command's &quot;--post-format&quot; option.</dd> 
<dt>&quot;<b>feeds_format</b>&quot;: &quot;<i>fmt</i>&quot;</dt> 
<dd>The format to use for feed information printed in the &quot;feeds&quot; command. See also the &quot;feeds&quot; command's &quot;--feeds-format&quot; option.</dd> 
<dt>&quot;<b>autoclean</b>&quot;: <i>bool</i></dt> 
<dd>Boolean determining whether <b>noss</b> should automatically run the &quot;clean&quot; command after performing any operation. See also the &quot;--autoclean&quot; option.</dd> 
<dt>&quot;<b>time_format</b>&quot;: &quot;<i>fmt</i>&quot;</dt> 
<dd>The <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) format string to use for formatting %z times. See also the &quot;--time-format&quot; option.</dd>
</dl> <h2>NOSSUI</h2>
<p>For Unix-like systems, <b>noss</b> also comes with a script called <b>nossui</b>(1), which is a <b><a href="/docs/linux/man/1-dialog/">dialog</a></b>(1)-based frontend that provides a terminal user interface for <b>noss</b>. Not all of the functionality of <b>noss</b> is available through <b>nossui</b>(1), so it shouldn't be used as a complete replacement for <b>noss</b>, but it should be suitable for most of <b>noss</b>'s routine usage.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>NOSS_DATA</dt> 
<dd>Directory for <b>noss</b> to store program data in.</dd> 
<dt>NOSS_CONFIG</dt> 
<dd>Path to <b>noss</b>'s configuration file.</dd> 
<dt>NOSS_FEEDS</dt> 
<dd>Path to <b>noss</b>'s feeds file.</dd> 
<dt>XDG_DATA_HOME</dt> 
<dd>Directory for <b>noss</b> to store its data directory in, if no data directory path is configured otherwise.</dd> 
<dt>XDG_CONFIG_HOME</dt> 
<dd>Directory where <b>noss</b> looks for configuration in by default.</dd> 
<dt>PAGER</dt> 
<dd>Default pager to use for the &quot;read&quot; command.</dd> 
<dt>BROWSER</dt> 
<dd>Default browser to use for opening URLs.</dd>
</dl> <h2>CAVEATS</h2>
<p>Updating a feed too frequently can be wasteful on a server's resources, and in extreme cases could result in them banning you from accessing their feed. The acceptable frequency of feed updates varies from server to server, but a good rule of thumb is once per hour at most. You should also refrain from using the &quot;--unconditional&quot; option without a good reason.</p> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b>nossui</b>(1), <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1), <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1), <b><a href="/docs/linux/man/1-more/">more</a></b>(1), <b><a href="/docs/linux/man/1-sqlite3/">sqlite3</a></b>(1), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)</p>
