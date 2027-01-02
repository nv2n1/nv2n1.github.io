---
title: "MediaWiki::Bot(3)"
name: "mediawiki-bot"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mediawiki-bot/"
description: "MediaWiki::Bot – a high-level bot framework for interacting with MediaWiki wikis"
---

<p>MediaWiki::Bot – a high-level bot framework for interacting with MediaWiki wikis</p> <h2>VERSION</h2>
<p>version 5.007000</p> <h2>SYNOPSIS</h2>
<pre><code>    use MediaWiki::Bot qw(:constants);
    my $bot = MediaWiki::Bot-&gt;new({
        assert      =&gt; 'bot',
        host        =&gt; 'de.wikimedia.org',
        login_data  =&gt; { username =&gt; "Mike's bot account", password =&gt; "password" },
    });
    my $revid = $bot-&gt;get_last("User:Mike.lifeguard/sandbox", "Mike.lifeguard");
    print "Reverting to $revid\n" if defined($revid);
    $bot-&gt;revert('User:Mike.lifeguard', $revid, 'rvv');</code></pre><h2>DESCRIPTION</h2>
<p><b>MediaWiki::Bot</b> is a framework that can be used to write bots which interface with the MediaWiki API (&lt;http://en.wikipedia.org/w/api.php&gt;).</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $bot = MediaWiki::Bot({
        host     =&gt; 'en.wikipedia.org',
        operator =&gt; 'Mike.lifeguard',
    });
</pre>
<p>Calling &quot;MediaWiki::Bot-&gt;new()&quot; will create a new MediaWiki::Bot object. The only parameter is a hashref with keys:</p>
<ul> <li><i>agent</i> sets a custom useragent. It is recommended to use &quot;operator&quot; instead, which is all we need to do the right thing for you. If you really want to do it yourself, see &lt;https://meta.wikimedia.org/wiki/User-agent_policy&gt; for guidance on what information must be included.</li> <li><i>assert</i> sets a parameter for the AssertEdit extension (commonly 'bot') <p>Refer to &lt;http://mediawiki.org/wiki/Extension:AssertEdit&gt;.</p> </li> <li><i>operator</i> allows the bot to send you a message when it fails an assert. This is also the recommended way to customize the user agent string, which is required by the Wikimedia Foundation. A warning will be emitted if you omit this.</li> <li><i>maxlag</i> allows you to set the maxlag parameter (default is the recommended 5s). <p>Please refer to the MediaWiki documentation prior to changing this from the default.</p> </li> <li><i>protocol</i> allows you to specify 'http' or 'https' (default is 'http')</li> <li><i>host</i> sets the domain name of the wiki to connect to</li> <li><i>path</i> sets the path to api.php (with no leading or trailing slash)</li> <li><i>login_data</i> is a hashref of credentials to pass to &quot;login&quot;.</li> <li><i>debug</i> - whether to provide debug output. <p>1 provides only error messages; 2 provides further detail on internal operations.</p> </li>
</ul>
<p>For example:</p>

<pre>    my $bot = MediaWiki::Bot-&gt;new({
        assert      =&gt; 'bot',
        protocol    =&gt; 'https',
        host        =&gt; 'en.wikimedia.org',
        agent       =&gt; sprintf(
            'PerlWikiBot/%s (https://metacpan.org/MediaWiki::Bot; User:Mike.lifeguard)',
            MediaWiki::Bot-&gt;VERSION
        ),
        login_data  =&gt; { username =&gt; &quot;Mike's bot account&quot;, password =&gt; &quot;password&quot; },
    });
</pre>
<p>For backward compatibility, you can specify up to three parameters:</p>

<pre>    my $bot = MediaWiki::Bot-&gt;new('My custom useragent string', $assert, $operator);
</pre>
<p><b>This form is deprecated</b> will never do auto-login or autoconfiguration, and emits deprecation warnings.</p>
<p>For further reading:</p>
<ul> <li>MediaWiki::Bot wiki &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki&gt;</li> <li>&lt;Installing &quot;MediaWiki::Bot&quot; &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Install&gt;&gt;</li> <li>Creating a new bot &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Creating-a-new-bot&gt;</li> <li>Setting the wiki &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Setting-the-wiki&gt;</li> <li>Where is api.php &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Where-is-api.php&gt;</li>
</ul> <h3>set_wiki</h3>
<p>Set what wiki to use. The parameter is a hashref with keys:</p>
<ul> <li><i>host</i> - the domain name</li> <li><i>path</i> - the part of the path before api.php (usually 'w')</li> <li><i>protocol</i> is either 'http' or 'https'.</li>
</ul>
<p>If you don't set any parameter, it's previous value is used. If it has never been set, the default settings are 'http', 'en.wikipedia.org' and 'w'.</p>
<p>For example:</p>

<pre>    $bot-&gt;set_wiki({
        protocol    =&gt; 'https',
        host        =&gt; 'secure.wikimedia.org',
        path        =&gt; 'wikipedia/meta/w',
    });
</pre>
<p>For backward compatibility, you can specify up to two parameters:</p>

<pre>    $bot-&gt;set_wiki($host, $path);
</pre>
<p><b>This form is deprecated</b>, and will emit deprecation warnings.</p> <h3>login</h3>
<p>This method takes a hashref with keys <i>username</i> and <i>password</i> at a minimum. See &quot;Single User Login&quot; and &quot;Basic authentication&quot; for additional options.</p>
<p>Logs the use $username in, optionally using $password. First, an attempt will be made to use cookies to log in. If this fails, an attempt will be made to use the password provided to log in, if any. If the login was successful, returns true; false otherwise.</p>

<pre>    $bot-&gt;login({
        username =&gt; $username,
        password =&gt; $password,
    }) or die &quot;Login failed&quot;;
</pre>
<p>Once logged in, attempt to do some simple auto-configuration. At present, this consists of:</p>
<ul> <li>Warning if the account doesn't have the bot flag, and isn't a sysop account.</li> <li>Setting an appropriate default assert.</li>
</ul>
<p>You can skip this autoconfiguration by passing &quot;autoconfig =&gt; 0&quot;</p>
<p>For backward compatibility, you can call this as</p>

<pre>    $bot-&gt;login($username, $password);
</pre>
<p><b>This form is deprecated</b>, and will emit deprecation warnings. It will never do autoconfiguration or SUL login.</p>
<p><i>Single User Login</i></p>
<p>On WMF wikis, &quot;do_sul&quot; specifies whether to log in on all projects. The default is false. But even when false, you still get a CentralAuth cookie for, and are thus logged in on, all languages of a given domain (&quot;*.wikipedia.org&quot;, for example). When set, a login is done on each WMF domain so you are logged in on all ~800 content wikis. Since &quot;*.wikimedia.org&quot; is not possible, we explicitly include meta, commons, incubator, and wikispecies.</p>
<p><i>Basic authentication</i></p>
<p>If you need to supply basic auth credentials, pass a hashref of data as described by LWP::UserAgent:</p>

<pre>    $bot-&gt;login({
        username    =&gt; $username,
        password    =&gt; $password,
        basic_auth  =&gt; {    netloc  =&gt; &quot;private.wiki.com:80&quot;,
                            realm   =&gt; &quot;Authentication Realm&quot;,
                            uname   =&gt; &quot;Basic auth username&quot;,
                            pass    =&gt; &quot;password&quot;,
                        }
    }) or die &quot;Couldn't log in&quot;;
</pre>
<p><i>Bot passwords</i></p>
<p>&quot;MediaWiki::Bot&quot; doesn't yet support the more complicated (but more secure) oAuth login flow for bots. Instead, we support a simpler &quot;bot password&quot;, which is a generated password connected to a (possibly-reduced) set of on-wiki privileges, and IP ranges from which it can be used.</p>
<p>To create one, visit &quot;Special:BotPasswords&quot; on the wiki. Enter a label for the password, then select the privileges you want to use with that password. This set should be as restricted as possible; most bots only edit existing pages. Keeping the set of privileges as restricted as possible limits the possible damage if the password were ever compromised.</p>
<p>Submit the form, and you'll be given a new &quot;username&quot; that looks like &quot;AccountUsername@bot_password_label&quot;, and a generated bot password. To log in, provide those to &quot;MediaWiki::Bot&quot; verbatim.</p>
<p><b>References:</b> API:Login &lt;https://www.mediawiki.org/wiki/API:Login&gt;, Logging in &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Logging-in&gt;</p> <h3>logout</h3>
<pre>    $bot-&gt;logout();
</pre>
<p>The logout method logs the bot out of the wiki. This invalidates all login cookies.</p>
<p><b>References:</b> API:Logging out &lt;https://www.mediawiki.org/wiki/API:Logout&gt;</p> <h3>edit</h3>
<pre>    my $text = $bot-&gt;get_text('My page');
    $text .= &quot;\n\n* More text\n&quot;;
    $bot-&gt;edit({
        page    =&gt; 'My page',
        text    =&gt; $text,
        summary =&gt; 'Adding new content',
        section =&gt; 'new',
    });
</pre>
<p>This method edits a wiki page, and takes a hashref of data with keys:</p>
<ul> <li><i>page</i> - the page title to edit</li> <li><i>text</i> - the page text to write</li> <li><i>summary</i> - an edit summary</li> <li><i>minor</i> - whether to mark the edit as minor or not (boolean)</li> <li><i>bot</i> - whether to mark the edit as a bot edit (boolean)</li> <li><i>assertion</i> - usually 'bot', but see &lt;http://mediawiki.org/wiki/Extension:AssertEdit&gt;.</li> <li><i>section</i> - edit a single section (identified by number) instead of the whole page</li>
</ul>
<p>An MD5 hash is sent to guard against data corruption while in transit.</p>
<p>You can also call this as:</p>

<pre>    $bot-&gt;edit($page, $text, $summary, $is_minor, $assert, $markasbot);
</pre>
<p><b>This form is deprecated</b>, and will emit deprecation warnings.</p>
<p><i>CAPTCHAs</i></p>
<p>If a CAPTCHA &lt;https://en.wikipedia.org/wiki/CAPTCHA&gt; is encountered, the call to &quot;edit&quot; will return false, with the error code set to &quot;ERR_CAPTCHA&quot; and the details informing you that solving a CAPTCHA is required for this action. The information you need to actually solve the captcha (for example the URL for the image) is given in &quot;$bot-&gt;{error}-&gt;{captcha}&quot; as a hash reference. You will want to grab the keys 'url' (a relative URL to the image) and 'id' (the ID of the CAPTCHA). Once you have solved the CAPTCHA (presumably by interacting with a human), retry the edit, adding &quot;captcha_id&quot; and &quot;captcha_solution&quot; parameters:</p>

<pre>    my $edit = {page =&gt; 'Main Page', text =&gt; 'got your nose'};
    my $edit_status = $bot-&gt;edit($edit);
    if (not $edit_status) {
        if ($bot-&gt;{error}-&gt;{code} == ERR_CAPTCHA) {
            my @captcha_uri = split /\Q?/, $bot-&gt;{error}{captcha}{url}, 2;
            my $image = URI-&gt;new(sprintf '%s://%s%s?%s' =&gt;
                $bot-&gt;{protocol}, $bot-&gt;{host}, $captcha_uri[0], $captcha_uri[1],
            );
            require Term::ReadLine;
            my $term = Term::ReadLine-&gt;new('Solve the captcha');
            $term-&gt;ornaments(0);
            my $answer = $term-&gt;readline(&quot;Please solve $image and type the answer: &quot;);
            # Add new CAPTCHA params to the edit we're attempting
            $edit-&gt;{captcha_id} = $bot-&gt;{error}-&gt;{captcha}-&gt;{id};
            $edit-&gt;{captcha_solution} = $answer;
            $status = $bot-&gt;edit($edit);
        }
    }
</pre>
<p><b>References:</b> Editing pages &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Editing-pages&gt;, API:Edit &lt;https://www.mediawiki.org/wiki/API:Edit&gt;, API:Tokens &lt;https://www.mediawiki.org/wiki/API:Tokens&gt;</p> <h3>move</h3>
<pre>    $bot-&gt;move($from_title, $to_title, $reason, $options_hashref);
</pre>
<p>This moves a wiki page.</p>
<p>If you wish to specify more options (like whether to suppress creation of a redirect), use $options_hashref, which has keys:</p>
<ul> <li><i>movetalk</i> specifies whether to attempt to the talk page.</li> <li><i>noredirect</i> specifies whether to suppress creation of a redirect.</li> <li><i>movesubpages</i> specifies whether to move subpages, if applicable.</li> <li><i>watch</i> and <i>unwatch</i> add or remove the page and the redirect from your watchlist.</li> <li><i>ignorewarnings</i> ignores warnings.</li>
</ul>

<pre>    my @pages = (&quot;Humor&quot;, &quot;Rumor&quot;);
    foreach my $page (@pages) {
        my $to = $page;
        $to =~ s/or$/our/;
        $bot-&gt;move($page, $to, &quot;silly 'merricans&quot;);
    }
</pre>
<p><b>References:</b> API:Move &lt;https://www.mediawiki.org/wiki/API:Move&gt;</p> <h3>get_history</h3>
<pre>    my @hist = $bot-&gt;get_history($title);
    my @hist = $bot-&gt;get_history($title, $additional_params);
</pre>
<p>Returns an array containing the history of the specified page $title.</p>
<p>The optional hash ref $additional_params can be used to tune the query by API parameters, such as 'rvlimit' to return only 'rvlimit' number of revisions (default is as many as possible, but may be limited per query) or 'rvdir' to set the chronological direction.</p>
<p>Example:</p>

<pre>    my @hist = $bot-&gt;get_history('Main Page', {'rvlimit' =&gt; 10, 'rvdir' =&gt; 'older'})
</pre>
<p>The array returned contains hashrefs with keys: revid, user, comment, minor, timestamp_date, and timestamp_time.</p>
<p>For backward compatibility, you can specify up to four parameters:</p>

<pre>    my @hist = $bot-&gt;get_history($title, $limit, $revid, $direction);
</pre>
<p><b>References</b>: Getting page history &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Getting-page-history&gt;, API:Properties#revisions &lt;https://www.mediawiki.org/wiki/API:Properties#revisions_.2F_rv&gt;</p> <h3>get_history_step_by_step</h3>
<pre>    my @hist = $bot-&gt;get_history_step_by_step($title);
    my @hist = $bot-&gt;get_history_step_by_step($title, $additional_params);
</pre>
<p>Same as <b>get_history()</b>, but does not return the full history at once, but let's you loop through it.</p>
<p>The optional call-by-reference hash ref $additional_params can be used to loop through a page's full history by using the 'continue' param returned by the API.</p>
<p>Example:</p>

<pre>    my $ready;
    my $filter_params = {};
    while(!$ready){
        my @hist = $bot-&gt;get_history_step_by_step($page, $filter_params);
        if(@hist == 0 || !defined($filter_params-&gt;{'continue'})){
            $ready = 1;
        }
        # do something with @hist
    }
</pre>
<p><b>References</b>: Getting page history &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Getting-page-history&gt;, API:Properties#revisions &lt;https://www.mediawiki.org/wiki/API:Properties#revisions_.2F_rv&gt;</p> <h3>get_text</h3>
<p>Returns the wikitext of the specified $page_title. The first parameter $page_title is the only required one.</p>
<p>The second parameter is a hashref with the following independent optional keys:</p>
<ul> <li>&quot;rvstartid&quot; - if defined, this function returns the text of that revision, otherwise the newest revision will be used.</li> <li>&quot;rvsection&quot; - if defined, returns the text of that section. Otherwise the whole page text will be returned.</li> <li>&quot;pageid&quot; - this is an output parameter and can be used to fetch the id of a page without the need of calling &quot;get_id&quot; additionally. Note that the value of this param is ignored and it will be overwritten by this function.</li> <li>&quot;rv...&quot; - any param starting with 'rv' will be forwarded to the api call.</li>
</ul>
<p>A blank page will return wikitext of &quot;&quot; (which evaluates to false in Perl, but is defined); a nonexistent page will return undef (which also evaluates to false in Perl, but is obviously undefined). You can distinguish between blank and nonexistent pages by using defined:</p>

<pre>    # simple example
    my $wikitext = $bot-&gt;get_text('Page title');
    print &quot;Wikitext: $wikitext\n&quot; if defined $wikitext;
    # advanced example
    my $options = {'revid'=&gt;123456, 'section_number'=&gt;2};
    $wikitext = $bot-&gt;get_text('Page title', $options);
    die &quot;error, see API error message\n&quot; unless defined $options-&gt;{'pageid'};
    warn &quot;page doesn't exist\n&quot; if $options-&gt;{'pageid'} == MediaWiki::Bot::PAGE_NONEXISTENT;
    print &quot;Wikitext: $wikitext\n&quot; if defined $wikitext;
</pre>
<p><b>References:</b> Fetching page text &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Fetching-page-text&gt;, API:Properties#revisions &lt;https://www.mediawiki.org/wiki/API:Properties#revisions_.2F_rv&gt;</p>
<p>For backward-compatibility the params &quot;revid&quot; and &quot;section_number&quot; may also be given as scalar parameters:</p>

<pre>    my $wikitext = $bot-&gt;get_text('Page title', 123456, 2);
    print &quot;Wikitext: $wikitext\n&quot; if defined $wikitext;
</pre> <h3>get_id</h3>
<p>Returns the id of the specified $page_title. Returns undef if page does not exist.</p>

<pre>    my $pageid = $bot-&gt;get_id(&quot;Main Page&quot;);
    die &quot;Page doesn't exist\n&quot; if !defined($pageid);
</pre>
<p><b>Revisions:</b> API:Properties#info &lt;https://www.mediawiki.org/wiki/API:Properties#info_.2F_in&gt;</p> <h3>get_pages</h3>
<p>Returns the text of the specified pages in a hashref. Content of undef means page does not exist. Also handles redirects or article names that use namespace aliases.</p>

<pre>    my @pages = ('Page 1', 'Page 2', 'Page 3');
    my $thing = $bot-&gt;get_pages(\@pages);
    foreach my $page (keys %$thing) {
        my $text = $thing-&gt;{$page};
        print &quot;$text\n&quot; if defined($text);
    }
</pre>
<p><b>References:</b> Fetching page text &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Fetching-page-text&gt;, API:Properties#revisions &lt;https://www.mediawiki.org/wiki/API:Properties#revisions_.2F_rv&gt;</p> <h3>get_image</h3>
<pre>    $buffer = $bot-&gt;get_image('File:Foo.jpg', { width=&gt;256, height=&gt;256 });
</pre>
<p>Download an image from a wiki. This is derived from a similar function in MediaWiki::API. This one allows the image to be scaled down by passing a hashref with height &amp; width parameters.</p>
<p>It returns raw data in the original format. You may simply spew it to a file, or process it directly with a library such as Imager.</p>

<pre>    use File::Slurp qw(write_file);
    my $img_data = $bot-&gt;get_image('File:Foo.jpg');
    write_file( 'Foo.jpg', {binmode =&gt; ':raw'}, \$img_data );
</pre>
<p>Images are scaled proportionally. (height/width) will remain constant, except for rounding errors.</p>
<p>Height and width parameters describe the <b>maximum</b> dimensions. A 400x200 image will never be scaled to greater dimensions. You can scale it yourself; having the wiki do it is just lazy &amp; selfish.</p>
<p><b>References:</b> API:Properties#imageinfo &lt;https://www.mediawiki.org/wiki/API:Properties#imageinfo_.2F_ii&gt;</p> <h3>revert</h3>
<p>Reverts the specified $page_title to $revid, with an edit summary of $summary. A default edit summary will be used if $summary is omitted.</p>

<pre>    my $revid = $bot-&gt;get_last(&quot;User:Mike.lifeguard/sandbox&quot;, &quot;Mike.lifeguard&quot;);
    print &quot;Reverting to $revid\n&quot; if defined($revid);
    $bot-&gt;revert('User:Mike.lifeguard', $revid, 'rvv');
</pre>
<p><b>References:</b> API:Edit &lt;https://www.mediawiki.org/wiki/API:Edit&gt;</p> <h3>undo</h3>
<pre>    $bot-&gt;undo($title, $revid, $summary, $after);
</pre>
<p>Reverts the specified $revid, with an edit summary of $summary, using the undo function. To undo all revisions from $revid up to but not including this one, set $after to another revid. If not set, just undo the one revision ($revid).</p>
<p><b>References:</b> API:Edit &lt;https://www.mediawiki.org/wiki/API:Edit&gt;</p> <h3>get_last</h3>
<p>Returns the revid of the last revision to $page not made by $user. undef is returned if no result was found, as would be the case if the page is deleted.</p>

<pre>    my $revid = $bot-&gt;get_last('User:Mike.lifeguard/sandbox', 'Mike.lifeguard');
    if defined($revid) {
        print &quot;Reverting to $revid\n&quot;;
        $bot-&gt;revert('User:Mike.lifeguard', $revid, 'rvv');
    }
</pre>
<p><b>References:</b> API:Properties#revisions &lt;https://www.mediawiki.org/wiki/API:Properties#revisions_.2F_rv&gt;</p> <h3>update_rc</h3>
<p><b>This method is deprecated</b>, and will emit deprecation warnings. Replace calls to &quot;update_rc()&quot; with calls to the newer &quot;recentchanges()&quot;, which returns all available data, including rcid.</p>
<p>Returns an array containing the $limit most recent changes to the wiki's <i>main</i> <i>namespace</i>. The array contains hashrefs with keys title, revid, old_revid, and timestamp.</p>

<pre>    my @rc = $bot-&gt;update_rc(5);
    foreach my $hashref (@rc) {
        my $title = $hash-&gt;{'title'};
        print &quot;$title\n&quot;;
    }
</pre>
<p>The &quot;Options hashref&quot; is also available:</p>

<pre>    # Use a callback for incremental processing:
    my $options = { hook =&gt; \&amp;mysub, };
    $bot-&gt;update_rc($options);
    sub mysub {
        my ($res) = @_;
        foreach my $hashref (@$res) {
            my $page = $hashref-&gt;{'title'};
            print &quot;$page\n&quot;;
        }
    }
</pre> <h3>recentchanges($wiki_hashref, $options_hashref)</h3>
<p>Returns an array of hashrefs containing recentchanges data.</p>
<p>The first parameter is a hashref with the following keys:</p>
<ul> <li><i>ns</i> - the namespace number, or an arrayref of numbers to specify several; default is the main namespace</li> <li><i>limit</i> - the number of rows to fetch; default is 50</li> <li><i>user</i> - only list changes by this user</li> <li><i>show</i> - itself a hashref where the key is a category and the value is a boolean. If true, the category will be included; if false, excluded. The categories are kinds of edits: minor, bot, anon, redirect, patrolled. See &quot;rcshow&quot; at &lt;http://www.mediawiki.org/wiki/API:Recentchanges#Parameters&gt;.</li>
</ul>
<p>An &quot;Options hashref&quot; can be used as the second parameter:</p>

<pre>    my @rc = $bot-&gt;recentchanges({ ns =&gt; 4, limit =&gt; 100 });
    foreach my $hashref (@rc) {
        print $hashref-&gt;{title} . &quot;\n&quot;;
    }
    # Or, use a callback for incremental processing:
    $bot-&gt;recentchanges({ ns =&gt; [0,1], limit =&gt; 500 }, { hook =&gt; \&amp;mysub });
    sub mysub {
        my ($res) = @_;
        foreach my $hashref (@$res) {
            my $page = $hashref-&gt;{title};
            print &quot;$page\n&quot;;
        }
    }
</pre>
<p>The hashref returned might contain the following keys:</p>
<ul> <li><i>ns</i> - the namespace number</li> <li><i>revid</i></li> <li><i>old_revid</i></li> <li><i>timestamp</i></li> <li><i>rcid</i> - can be used with &quot;patrol&quot;</li> <li><i>pageid</i></li> <li><i>type</i> - one of edit, new, log (there may be others)</li> <li><i>title</i></li>
</ul>
<p>For backwards compatibility, the previous method signature is still supported:</p>

<pre>    $bot-&gt;recentchanges($ns, $limit, $options_hashref);
</pre>
<p><b>References:</b> API:Recentchanges &lt;https://www.mediawiki.org/wiki/API:Recentchanges&gt;</p> <h3>what_links_here</h3>
<p>Returns an array containing a list of all pages linking to $page.</p>
<p>Additional optional parameters are:</p>
<ul> <li>One of: all (default), redirects, or nonredirects.</li> <li>A namespace number to search (pass an arrayref to search in multiple namespaces)</li> <li>An &quot;Options hashref&quot;.</li>
</ul>
<p>A typical query:</p>

<pre>    my @links = $bot-&gt;what_links_here(&quot;Meta:Sandbox&quot;,
        undef, 1,
        { hook=&gt;\&amp;mysub }
    );
    sub mysub{
        my ($res) = @_;
        foreach my $hash (@$res) {
            my $title = $hash-&gt;{'title'};
            my $is_redir = $hash-&gt;{'redirect'};
            print &quot;Redirect: $title\n&quot; if $is_redir;
            print &quot;Page: $title\n&quot; unless $is_redir;
        }
    }
</pre>
<p>Transclusions are no longer handled by <b>what_links_here()</b> - use &quot;list_transclusions&quot; instead.</p>
<p><b>References:</b> Listing incoming links &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Listing-incoming-links&gt;, API:Backlinks &lt;https://www.mediawiki.org/wiki/API:Backlinks&gt;</p> <h3>list_transclusions</h3>
<p>Returns an array containing a list of all pages transcluding $page.</p>
<p>Other parameters are:</p>
<ul> <li>One of: all (default), redirects, or nonredirects</li> <li>A namespace number to search (pass an arrayref to search in multiple namespaces).</li> <li>$options_hashref as described by MediaWiki::API: <p>Set max to limit the number of queries performed.</p> <p>Set hook to a subroutine reference to use a callback hook for incremental processing.</p> <p>Refer to the section on &quot;linksearch&quot; for examples.</p> </li>
</ul>
<p>A typical query:</p>

<pre>    $bot-&gt;list_transclusions(&quot;Template:Tlx&quot;, undef, 4, {hook =&gt; \&amp;mysub});
    sub mysub{
        my ($res) = @_;
        foreach my $hash (@$res) {
            my $title = $hash-&gt;{'title'};
            my $is_redir = $hash-&gt;{'redirect'};
            print &quot;Redirect: $title\n&quot; if $is_redir;
            print &quot;Page: $title\n&quot; unless $is_redir;
        }
    }
</pre>
<p><b>References:</b> Listing transclusions &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Listing-transclusions&gt; API:Embeddedin &lt;https://www.mediawiki.org/wiki/API:Embeddedin&gt;</p> <h3>get_pages_in_category</h3>
<p>Returns an array containing the names of all pages in the specified category (include the Category: prefix). Does not recurse into sub-categories.</p>

<pre>    my @pages = $bot-&gt;get_pages_in_category('Category:People on stamps of Gabon');
    print &quot;The pages in Category:People on stamps of Gabon are:\n@pages\n&quot;;
</pre>
<p>The options hashref is as described in &quot;Options hashref&quot;. Use &quot;{ max =&gt; 0 }&quot; to get all results.</p>
<p><b>References:</b> Listing category contents &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Listing-category-contents&gt;, API:Categorymembers &lt;https://www.mediawiki.org/wiki/API:Categorymembers&gt;</p> <h3>get_all_pages_in_category</h3>
<pre>    my @pages = $bot-&gt;get_all_pages_in_category($category, $options_hashref);
</pre>
<p>Returns an array containing the names of <b>all</b> pages in the specified category (include the Category: prefix), including sub-categories. The $options_hashref is described fully in &quot;Options hashref&quot;.</p>
<p><b>References:</b> Listing category contents &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Listing-category-contents&gt;, API:Categorymembers &lt;https://www.mediawiki.org/wiki/API:Categorymembers&gt;</p> <h3>get_all_categories</h3>
<p>Returns an array containing the names of all categories.</p>

<pre>    my @categories = $bot-&gt;get_all_categories();
    print &quot;The categories are:\n@categories\n&quot;;
</pre>
<p>Use &quot;{ max =&gt; 0 }&quot; to get all results. The default number of categories returned is 10, the maximum allowed is 500.</p>
<p><b>References:</b> API:Allcategories &lt;https://www.mediawiki.org/wiki/API:Allcategories&gt;</p> <h3>linksearch</h3>
<p>Runs a linksearch on the specified $link and returns an array containing anonymous hashes with keys 'url' for the outbound URL, and 'title' for the page the link is on.</p>
<p>Additional parameters are:</p>
<ul> <li>A namespace number to search (pass an arrayref to search in multiple namespaces).</li> <li>You can search by $protocol (http is default).</li> <li>$options_hashref is fully documented in &quot;Options hashref&quot;: <p>Set <i>max</i> in $options to get more than one query's worth of results:</p>  <pre>    my $options = { max =&gt; 10, }; # I only want some results
    my @links = $bot-&gt;linksearch(&quot;slashdot.org&quot;, 1, undef, $options);
    foreach my $hash (@links) {
        my $url = $hash-&gt;{'url'};
        my $page = $hash-&gt;{'title'};
        print &quot;$page: $url\n&quot;;
    }
    </pre> <p>Set <i>hook</i> to a subroutine reference to use a callback hook for incremental processing:</p>  <pre>    my $options = { hook =&gt; \&amp;mysub, }; # I want to do incremental processing
    $bot-&gt;linksearch(&quot;slashdot.org&quot;, 1, undef, $options);
    sub mysub {
        my ($res) = @_;
        foreach my $hashref (@$res) {
            my $url  = $hashref-&gt;{'url'};
            my $page = $hashref-&gt;{'title'};
            print &quot;$page: $url\n&quot;;
        }
    }
    </pre> </li>
</ul>
<p><b>References:</b> Finding external links &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Finding-external-links&gt;, API:Exturlusage &lt;https://www.mediawiki.org/wiki/API:Exturlusage&gt;</p> <h3>purge_page</h3>
<p>Purges the server cache of the specified $page. Returns true on success; false on failure. Pass an array reference to purge multiple pages.</p>
<p>If you really care, a true return value is the number of pages successfully purged. You could check that it is the same as the number you wanted to purge - maybe some pages don't exist, or you passed invalid titles, or you aren't allowed to purge the cache:</p>

<pre>    my @to_purge = ('Main Page', 'A', 'B', 'C', 'Very unlikely to exist');
    my $size = scalar @to_purge;
    print &quot;all-at-once:\n&quot;;
    my $success = $bot-&gt;purge_page(\@to_purge);
    if ($success == $size) {
        print &quot;@to_purge: OK ($success/$size)\n&quot;;
    }
    else {
        my $missed = @to_purge - $success;
        print &quot;We couldn't purge $missed pages (list was: &quot;
            . join(', ', @to_purge)
            . &quot;)\n&quot;;
    }
    # OR
    print &quot;\n\none-at-a-time:\n&quot;;
    foreach my $page (@to_purge) {
        my $ok = $bot-&gt;purge_page($page);
        print &quot;$page: $ok\n&quot;;
    }
</pre>
<p><b>References:</b> Purging the server cache &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/wiki/Purging-the-server-cache&gt;, API:Purge &lt;https://www.mediawiki.org/wiki/API:Purge&gt;</p> <h3>get_namespace_names</h3>
<pre>    my %namespace_names = $bot-&gt;get_namespace_names();
</pre>
<p>Returns a hash linking the namespace id, such as 1, to its named equivalent, such as &quot;Talk&quot;.</p>
<p><b>References:</b> API:Meta#siteinfo &lt;https://www.mediawiki.org/wiki/API:Meta#siteinfo_.2F_si&gt;</p> <h3>image_usage</h3>
<p>Gets a list of pages which include a certain $image. Include the &quot;File:&quot; namespace prefix to avoid incurring an extra round-trip (which will also emit a deprecation warnings).</p>
<p>Additional parameters are:</p>
<ul> <li>A namespace number to fetch results from (or an arrayref of multiple namespace numbers)</li> <li>One of all, redirect, or nonredirects.</li> <li>$options is a hashref as described in the section for &quot;linksearch&quot;.</li>
</ul>

<pre>    my @pages = $bot-&gt;image_usage(&quot;File:Albert Einstein Head.jpg&quot;);
</pre>
<p>Or, make use of the &quot;Options hashref&quot; to do incremental processing:</p>

<pre>    $bot-&gt;image_usage(&quot;File:Albert Einstein Head.jpg&quot;,
        undef, undef,
        { hook=&gt;\&amp;mysub, max=&gt;5 }
    );
    sub mysub {
        my $res = shift;
        foreach my $page (@$res) {
            my $title = $page-&gt;{'title'};
            print &quot;$title\n&quot;;
        }
    }
</pre>
<p><b>References:</b> API:Imageusage &lt;https://www.mediawiki.org/wiki/API:Imageusage&gt;</p> <h3>global_image_usage($image, $results, $filterlocal)</h3>
<p>Returns an array of hashrefs of data about pages which use the given image.</p>

<pre>    my @data = $bot-&gt;global_image_usage('File:Albert Einstein Head.jpg');
</pre>
<p>The keys in each hashref are title, url, and wiki. $results is the maximum number of results that will be returned (not the maximum number of requests that will be sent, like &quot;max&quot; in the &quot;Options hashref&quot;); the default is to attempt to fetch 500 (set to 0 to get all results). $filterlocal will filter out local uses of the image.</p>
<p><b>References:</b> Extension:GlobalUsage#API &lt;https://www.mediawiki.org/wiki/Extension:GlobalUsage#API&gt;</p> <h3>links_to_image</h3>
<p>A backward-compatible call to &quot;image_usage&quot;. You can provide only the image title.</p>
<p><b>This method is deprecated</b>, and will emit deprecation warnings.</p> <h3>is_blocked</h3>
<pre>    my $blocked = $bot-&gt;is_blocked('User:Mike.lifeguard');
</pre>
<p>Checks if a user is currently blocked.</p>
<p><b>References:</b> API:Blocks &lt;https://www.mediawiki.org/wiki/API:Blocks&gt;</p> <h3>test_blocked</h3>
<p>Retained for backwards compatibility. Use &quot;is_blocked&quot; for clarity.</p>
<p><b>This method is deprecated</b>, and will emit deprecation warnings.</p> <h3>test_image_exists</h3>
<p>Checks if an image exists at $page.</p>
<ul> <li>&quot;FILE_NONEXISTENT&quot; (0) means &quot;Nothing there&quot;</li> <li>&quot;FILE_LOCAL&quot; (1) means &quot;Yes, an image exists locally&quot;</li> <li>&quot;FILE_SHARED&quot; (2) means &quot;Yes, an image exists on Commons &lt;http://commons.wikimedia.org&gt;&quot;</li> <li>&quot;FILE_PAGE_TEXT_ONLY&quot; (3) means &quot;No image exists, but there is text on the page&quot;</li>
</ul>
<p>If you pass in an arrayref of images, you'll get out an arrayref of results.</p>

<pre>    use MediaWiki::Bot::Constants;
    my $exists = $bot-&gt;test_image_exists('File:Albert Einstein Head.jpg');
    if ($exists == FILE_NONEXISTENT) {
        print &quot;Doesn't exist\n&quot;;
    }
    elsif ($exists == FILE_LOCAL) {
        print &quot;Exists locally\n&quot;;
    }
    elsif ($exists == FILE_SHARED) {
        print &quot;Exists on Commons\n&quot;;
    }
    elsif ($exists == FILE_PAGE_TEXT_ONLY) {
        print &quot;Page exists, but no image\n&quot;;
    }
</pre>
<p><b>References:</b> API:Properties#imageinfo &lt;https://www.mediawiki.org/wiki/API:Properties#imageinfo_.2F_ii&gt;</p> <h3>get_pages_in_namespace</h3>
<pre>    $bot-&gt;get_pages_in_namespace($namespace, $limit, $options_hashref);
</pre>
<p>Returns an array containing the names of all pages in the specified namespace. The $namespace_id must be a number, not a namespace name.</p>
<p>Setting $page_limit is optional, and specifies how many items to retrieve at once. Setting this to 'max' is recommended, and this is the default if omitted. If $page_limit is over 500, it will be rounded up to the next multiple of 500. If $page_limit is set higher than you are allowed to use, it will silently be reduced. Consider setting key 'max' in the &quot;Options hashref&quot; to retrieve multiple sets of results:</p>

<pre>    # Gotta get 'em all!
    my @pages = $bot-&gt;get_pages_in_namespace(6, 'max', { max =&gt; 0 });
</pre>
<p><b>References:</b> API:Allpages &lt;https://www.mediawiki.org/wiki/API:Allpages&gt;</p> <h3>count_contributions</h3>
<pre>    my $count = $bot-&gt;count_contributions($user);
</pre>
<p>Uses the API to count $user's contributions.</p>
<p><b>References:</b> API:Users &lt;https://www.mediawiki.org/wiki/API:Users&gt;</p> <h3>timed_count_contributions</h3>
<pre>    ($timed_edits_count, $total_count) = $bot-&gt;timed_count_contributions($user, $days);
</pre>
<p>Uses the API to count $user's contributions in last number of $days and total number of user's contributions (if needed).</p>
<p>Example: If you want to get user contribs for last 30 and 365 days, and total number of edits you would write something like this:</p>

<pre>    my ($last30days, $total) = $bot-&gt;timed_count_contributions($user, 30);
    my $last365days = $bot-&gt;timed_count_contributions($user, 365);
</pre>
<p>You could get total number of edits also by separately calling count_contributions like this:</p>

<pre>    my $total = $bot-&gt;count_contributions($user);
</pre>
<p>and use timed_count_contributions only in scalar context, but that would mean one more call to server (meaning more server load) of which you are excused as timed_count_contributions returns array with two parameters.</p>
<p><b>References:</b> Extension:UserDailyContribs &lt;https://www.mediawiki.org/wiki/Extension:UserDailyContribs&gt;</p> <h3>last_active</h3>
<pre>    my $latest_timestamp = $bot-&gt;last_active($user);
</pre>
<p>Returns the last active time of $user in &quot;YYYY-MM-DDTHH:MM:SSZ&quot;.</p>
<p><b>References:</b> API:Usercontribs &lt;https://www.mediawiki.org/wiki/API:Usercontribs&gt;</p> <h3>recent_edit_to_page</h3>
<pre>     my ($timestamp, $user) = $bot-&gt;recent_edit_to_page($title);
</pre>
<p>Returns timestamp and username for most recent (top) edit to $page.</p>
<p><b>References:</b> API:Properties#revisions &lt;https://www.mediawiki.org/wiki/API:Properties#revisions_.2F_rv&gt;</p> <h3>get_users</h3>
<pre>    my @recent_editors = $bot-&gt;get_users($title, $limit, $revid, $direction);
</pre>
<p>Gets the most recent editors to $page, up to $limit, starting from $revision and going in $direction.</p>
<p><b>References:</b> API:Properties#revisions &lt;https://www.mediawiki.org/wiki/API:Properties#revisions_.2F_rv&gt;</p> <h3>was_blocked</h3>
<pre>    for (&quot;Mike.lifeguard&quot;, &quot;Jimbo Wales&quot;) {
        print &quot;$_ was blocked\n&quot; if $bot-&gt;was_blocked($_);
    }
</pre>
<p>Returns whether $user has ever been blocked.</p>
<p><b>References:</b> API:Logevents &lt;https://www.mediawiki.org/wiki/API:Logevents&gt;</p> <h3>test_block_hist</h3>
<p>Retained for backwards compatibility. Use &quot;was_blocked&quot; for clarity.</p>
<p><b>This method is deprecated</b>, and will emit deprecation warnings.</p> <h3>expandtemplates</h3>
<pre>    my $expanded = $bot-&gt;expandtemplates($title, $wikitext);
</pre>
<p>Expands templates on $page, using $text if provided, otherwise loading the page text automatically.</p>
<p><b>References:</b> API:Parsing wikitext &lt;https://www.mediawiki.org/wiki/API:Parsing_wikitext&gt;</p> <h3>get_allusers</h3>
<pre>    my @users = $bot-&gt;get_allusers($limit, $user_group, $options_hashref);
</pre>
<p>Returns an array of all users. Default $limit is 500. Optionally specify a $group (like 'sysop') to list that group only. The last optional parameter is an &quot;Options hashref&quot;.</p>
<p><b>References:</b> API:Allusers &lt;https://www.mediawiki.org/wiki/API:Allusers&gt;</p> <h3>db_to_domain</h3>
<p>Converts a wiki/database name (enwiki) to the domain name (en.wikipedia.org).</p>

<pre>    my @wikis = (&quot;enwiki&quot;, &quot;kowiki&quot;, &quot;bat-smgwiki&quot;, &quot;nonexistent&quot;);
    foreach my $wiki (@wikis) {
        my $domain = $bot-&gt;db_to_domain($wiki);
        next if !defined($domain);
        print &quot;$wiki: $domain\n&quot;;
    }
</pre>
<p>You can pass an arrayref to do bulk lookup:</p>

<pre>    my @wikis = (&quot;enwiki&quot;, &quot;kowiki&quot;, &quot;bat-smgwiki&quot;, &quot;nonexistent&quot;);
    my $domains = $bot-&gt;db_to_domain(\@wikis);
    foreach my $domain (@$domains) {
        next if !defined($domain);
        print &quot;$domain\n&quot;;
    }
</pre>
<p><b>References:</b> Extension:SiteMatrix &lt;https://www.mediawiki.org/wiki/Extension:SiteMatrix&gt;</p> <h3>domain_to_db</h3>
<pre>    my $db = $bot-&gt;domain_to_db($domain_name);
</pre>
<p>As you might expect, does the opposite of &quot;domain_to_db&quot;: Converts a domain name (meta.wikimedia.org) into a database/wiki name (metawiki).</p>
<p><b>References:</b> Extension:SiteMatrix &lt;https://www.mediawiki.org/wiki/Extension:SiteMatrix&gt;</p> <h3>diff</h3>
<p>This allows retrieval of a diff from the API. The return is a scalar containing the <i>HTML table</i> of the diff. Options are passed as a hashref with keys:</p>
<ul> <li><i>title</i> is the title to use. Provide <i>either</i> this or revid.</li> <li><i>revid</i> is any revid to diff from. If you also specified title, only title will be honoured.</li> <li><i>oldid</i> is an identifier to diff to. This can be a revid, or the special values 'cur', 'prev' or 'next'</li>
</ul>
<p><b>References:</b> API:Properties#revisions &lt;https://www.mediawiki.org/wiki/API:Properties#revisions_.2F_rv&gt;</p> <h3>prefixindex</h3>
<p>This returns an array of hashrefs containing page titles that start with the given $prefix. The hashref has keys 'title' and 'redirect' (present if the page is a redirect, not present otherwise).</p>
<p>Additional parameters are:</p>
<ul> <li>One of all, redirects, or nonredirects</li> <li>A single namespace number (unlike linksearch etc, which can accept an arrayref of numbers).</li> <li>$options_hashref as described in &quot;Options hashref&quot;.</li>
</ul>

<pre>    my @prefix_pages = $bot-&gt;prefixindex(&quot;User:Mike.lifeguard&quot;);
    # Or, the more efficient equivalent
    my @prefix_pages = $bot-&gt;prefixindex(&quot;Mike.lifeguard&quot;, 2);
    foreach my $hashref (@pages) {
        my $title = $hashref-&gt;{'title'};
        if $hashref-&gt;{'redirect'} {
            print &quot;$title is a redirect\n&quot;;
        }
        else {
            print &quot;$title\n is not a redirect\n&quot;;
        }
    }
</pre>
<p><b>References:</b> API:Allpages &lt;https://www.mediawiki.org/wiki/API:Allpages&gt;</p> <h3>search</h3>
<p>This is a simple search for your $search_term in page text. It returns an array of page titles matching.</p>
<p>Additional optional parameters are:</p>
<ul> <li>A namespace number to search in, or an arrayref of numbers (default is the main namespace)</li> <li>$options_hashref is a hashref as described in &quot;Options hashref&quot;:</li>
</ul>

<pre>    my @pages = $bot-&gt;search(&quot;Mike.lifeguard&quot;, 2);
    print &quot;@pages\n&quot;;
</pre>
<p>Or, use a callback for incremental processing:</p>

<pre>    my @pages = $bot-&gt;search(&quot;Mike.lifeguard&quot;, 2, { hook =&gt; \&amp;mysub });
    sub mysub {
        my ($res) = @_;
        foreach my $hashref (@$res) {
            my $page = $hashref-&gt;{'title'};
            print &quot;$page\n&quot;;
        }
    }
</pre>
<p><b>References:</b> API:Search &lt;https://www.mediawiki.org/wiki/API:Search&gt;</p> <h3>get_log</h3>
<p>This fetches log entries, and returns results as an array of hashes. The first parameter is a hashref with keys:</p>
<ul> <li><i>type</i> is the log type (block, delete...)</li> <li><i>user</i> is the user who <i>performed</i> the action. Do not include the User: prefix</li> <li><i>target</i> is the target of the action. Where an action was performed to a page, it is the page title. Where an action was performed to a user, it is User:$username.</li>
</ul>
<p>The second is the familiar &quot;Options hashref&quot;.</p>

<pre>    my $log = $bot-&gt;get_log({
            type =&gt; 'block',
            user =&gt; 'User:Mike.lifeguard',
        });
    foreach my $entry (@$log) {
        my $user = $entry-&gt;{'title'};
        print &quot;$user\n&quot;;
    }
    $bot-&gt;get_log({
            type =&gt; 'block',
            user =&gt; 'User:Mike.lifeguard',
        },
        { hook =&gt; \&amp;mysub, max =&gt; 10 }
    );
    sub mysub {
        my ($res) = @_;
        foreach my $hashref (@$res) {
            my $title = $hashref-&gt;{'title'};
            print &quot;$title\n&quot;;
        }
    }
</pre>
<p><b>References:</b> API:Logevents &lt;https://www.mediawiki.org/wiki/API:Logevents&gt;</p> <h3>is_g_blocked</h3>
<pre>    my $is_globally_blocked = $bot-&gt;is_g_blocked('127.0.0.1');
</pre>
<p>Returns what IP/range block <i>currently in place</i> affects the IP/range. The return is a scalar of an IP/range if found (evaluates to true in boolean context); undef otherwise (evaluates false in boolean context). Pass in a single IP or CIDR range.</p>
<p><b>References:</b> Extension:GlobalBlocking &lt;https://www.mediawiki.org/wiki/Extension:GlobalBlocking/API&gt;</p> <h3>was_g_blocked</h3>
<pre>    print &quot;127.0.0.1 was globally blocked\n&quot; if $bot-&gt;was_g_blocked('127.0.0.1');
</pre>
<p>Returns whether an IP/range was ever globally blocked. You should probably call this method only when your bot is operating on Meta - this method will warn if not.</p>
<p><b>References:</b> API:Logevents &lt;https://www.mediawiki.org/wiki/API:Logevents&gt;</p> <h3>was_locked</h3>
<pre>    my $was_locked = $bot-&gt;was_locked('Mike.lifeguard');
</pre>
<p>Returns whether a user was ever locked. You should probably call this method only when your bot is operating on Meta - this method will warn if not.</p>
<p><b>References:</b> API:Logevents &lt;https://www.mediawiki.org/wiki/API:Logevents&gt;</p> <h3>get_protection</h3>
<p>Returns data on page protection as a array of up to two hashrefs. Each hashref has a type, level, and expiry. Levels are 'sysop' and 'autoconfirmed'; types are 'move' and 'edit'; expiry is a timestamp. Additionally, the key 'cascade' will exist if cascading protection is used.</p>

<pre>    my $page = 'Main Page';
    $bot-&gt;edit({
        page    =&gt; $page,
        text    =&gt; rand(),
        summary =&gt; 'test',
    }) unless $bot-&gt;get_protection($page);
</pre>
<p>You can also pass an arrayref of page titles to do bulk queries:</p>

<pre>    my @pages = ('Main Page', 'User:Mike.lifeguard', 'Project:Sandbox');
    my $answer = $bot-&gt;get_protection(\@pages);
    foreach my $title (keys %$answer) {
        my $protected = $answer-&gt;{$title};
        print &quot;$title is protected\n&quot; if $protected;
        print &quot;$title is unprotected\n&quot; unless $protected;
    }
</pre>
<p><b>References:</b> API:Properties#info &lt;https://www.mediawiki.org/wiki/API:Properties#info_.2F_in&gt;</p> <h3>is_protected</h3>
<p>This is a synonym for &quot;get_protection&quot;, which should be used in preference.</p>
<p><b>This method is deprecated</b>, and will emit deprecation warnings.</p> <h3>patrol</h3>
<pre>    $bot-&gt;patrol($rcid);
</pre>
<p>Marks a page or revision identified by the $rcid as patrolled. To mark several RCIDs as patrolled, you may pass an arrayref of them. Returns false and sets &quot;$bot-&gt;{error}&quot; if the account cannot patrol.</p>
<p><b>References:</b> API:Patrol &lt;https://www.mediawiki.org/wiki/API:Patrol&gt;</p> <h3>email</h3>
<pre>    $bot-&gt;email($user, $subject, $body);
</pre>
<p>This allows you to send emails through the wiki. All 3 of $user (without the User: prefix), $subject and $body are required. If $user is an arrayref, this will send the same email (subject and body) to all users.</p>
<p><b>References:</b> API:Email &lt;https://www.mediawiki.org/wiki/API:Email&gt;</p> <h3>top_edits</h3>
<p>Returns an array of the page titles where the $user is the latest editor. The second parameter is the familiar $options_hashref.</p>

<pre>    my @pages = $bot-&gt;top_edits(&quot;Mike.lifeguard&quot;, {max =&gt; 5});
    foreach my $page (@pages) {
        $bot-&gt;rollback($page, &quot;Mike.lifeguard&quot;);
    }
</pre>
<p>Note that accessing the data with a callback happens <b>before</b> filtering the top edits is done. For that reason, you should use &quot;contributions&quot; if you need to use a callback. If you use a callback with <b>top_edits()</b>, you <b>will not</b> necessarily get top edits returned. It is only safe to use a callback if you <i>check</i> that it is a top edit:</p>

<pre>    $bot-&gt;top_edits(&quot;Mike.lifeguard&quot;, { hook =&gt; \&amp;rv });
    sub rv {
        my $data = shift;
        foreach my $page (@$data) {
            if (exists($page-&gt;{'top'})) {
                $bot-&gt;rollback($page-&gt;{'title'}, &quot;Mike.lifeguard&quot;);
            }
        }
    }
</pre>
<p><b>References:</b> API:Usercontribs &lt;https://www.mediawiki.org/wiki/API:Usercontribs&gt;</p> <h3>contributions</h3>
<pre>    my @contribs = $bot-&gt;contributions($user, $namespace, $options, $from, $to);
</pre>
<p>Returns an array of hashrefs of data for the user's contributions. $namespace can be an arrayref of namespace numbers. $options can be specified as in &quot;linksearch&quot;. $from and $to are optional timestamps. ISO 8601 date and time is recommended: 2001-01-15T14:56:00Z, see &lt;https://www.mediawiki.org/wiki/Timestamp&gt; for all possible formats. Note that $from (=ucend) has to be before $to (=ucstart), unlike direct API access.</p>
<p>Specify an arrayref of users to get results for multiple users.</p>
<p><b>References:</b> API:Usercontribs &lt;https://www.mediawiki.org/wiki/API:Usercontribs&gt;</p> <h3>upload</h3>
<pre>    $bot-&gt;upload({ data =&gt; $file_contents, summary =&gt; 'uploading file' });
    $bot-&gt;upload({ file =&gt; $file_name,     title   =&gt; 'Target filename.png' });
</pre>
<p>Upload a file to the wiki. Specify the file by either giving the filename, which will be read in, or by giving the data directly.</p>
<p><b>References:</b> API:Upload &lt;https://www.mediawiki.org/wiki/API:Upload&gt;</p> <h3>upload_from_url</h3>
<p>Upload file directly from URL to the wiki. Specify URL, the new filename and summary. Summary and new filename are optional.</p>

<pre>    $bot-&gt;upload_from_url({
        url =&gt; 'http://some.domain.ext/pic.png',
        title =&gt; 'Target_filename.png',
        summary =&gt; 'uploading new pic',
    });
</pre>
<p>If on your target wiki is enabled uploading from URL, meaning $wgAllowCopyUploads is set to true in LocalSettings.php and you have appropriate user rights, you can use this function to upload files to your wiki directly from remote server.</p>
<p><b>References:</b> API:Upload#Uploading_from_URL &lt;https://www.mediawiki.org/wiki/API:Upload#Uploading_from_URL&gt;</p> <h3>usergroups</h3>
<p>Returns a list of the usergroups a user is in:</p>

<pre>    my @usergroups = $bot-&gt;usergroups('Mike.lifeguard');
</pre>
<p><b>References:</b> API:Users &lt;https://www.mediawiki.org/wiki/API:Users&gt;</p> <h3>get_mw_version</h3>
<p>Returns a hash ref with the MediaWiki version. The hash ref contains the keys <i>major</i>, <i>minor</i>, <i>patch</i>, and <i>string</i>. Returns undef on errors.</p>

<pre>    my $mw_version = $bot-&gt;get_mw_version;
    # get version as string
    my $mw_ver_as_string = $mw_version-&gt;{'major'} . '.' . $mw_version-&gt;{'minor'};
    if(defined $mw_version-&gt;{'patch'}){
        $mw_ver_as_string .= '.' . $mw_version-&gt;{'patch'};
    }
    # or simply
    my $mw_ver_as_string = $mw_version-&gt;{'string'};
</pre>
<p><b>References:</b> API:Siteinfo &lt;https://www.mediawiki.org/wiki/API:Siteinfo&gt;</p> <h3>Options hashref</h3>
<p>This is passed through to the lower-level interface MediaWiki::API, and is fully documented there.</p>
<p>The hashref can have 3 keys:</p>
<dl> 
<dt>max</dt> 
<dd>Specifies the maximum number of queries to retrieve data from the wiki. This is independent of the <i>size</i> of each query (how many items each query returns). Set to 0 to retrieve all the results.</dd> 
<dt>hook</dt> 
<dd>Specifies a coderef to a hook function that can be used to process large lists as they come in. When this is used, your subroutine will get the raw data. This is noted in cases where it is known to be significant. For example, when using a hook with &quot;top_edits()&quot;, you need to check whether the edit is the top edit yourself - your subroutine gets results as they come in, and before they're filtered.</dd> 
<dt>skip_encoding</dt> 
<dd>MediaWiki's API uses UTF-8 and any 8 bit character string parameters are encoded automatically by the API call. If your parameters are already in UTF-8 this will be detected and the encoding will be skipped. If your parameters for some reason contain UTF-8 data but no UTF-8 flag is set (i.e. you did not use the &quot;use utf8;&quot; pragma) you should prevent re-encoding by passing an option &quot;skip_encoding =&gt; 1&quot;. For example:  <pre>    $category =&quot;Cat\x{e9}gorie:moyen_fran\x{e7}ais&quot;; # latin1 string
    $bot-&gt;get_all_pages_in_category($category); # OK
    $category = &quot;Cat&quot;. pack(&quot;U&quot;, 0xe9).&quot;gorie:moyen_fran&quot;.pack(&quot;U&quot;,0xe7).&quot;ais&quot;; # unicode string
    $bot-&gt;get_all_pages_in_category($category); # OK
    $category =&quot;Cat\x{c3}\x{a9}gorie:moyen_fran\x{c3}\x{a7}ais&quot;; # unicode data without utf-8 flag
    # $bot-&gt;get_all_pages_in_category($category); # NOT OK
    $bot-&gt;get_all_pages_in_category($category, { skip_encoding =&gt; 1 }); # OK
    </pre> <p>If you need this, it probably means you're doing something wrong. Feel free to ask for help.</p> </dd>
</dl> <h2>ERROR HANDLING</h2>
<p>All functions will return undef in any handled error situation. Further error data is stored in &quot;$bot-&gt;{error}-&gt;{code}&quot; and &quot;$bot-&gt;{error}-&gt;{details}&quot;.</p>
<p>Error codes are provided as constants in MediaWiki::Bot::Constants, and can also be imported through this module:</p>

<pre>    use MediaWiki::Bot qw(:constants);
</pre> <h2>AVAILABILITY</h2>
<p>The project homepage is &lt;https://metacpan.org/module/MediaWiki::Bot&gt;.</p>
<p>The latest version of this module is available from the Comprehensive Perl Archive Network (CPAN). Visit &lt;http://www.perl.com/CPAN/&gt; to find a CPAN site near you, or see &lt;https://metacpan.org/module/MediaWiki::Bot/&gt;.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot&gt; and may be cloned from &lt;git://github.com/MediaWiki-Bot/MediaWiki-Bot.git&gt;</p> <h2>BUGS AND LIMITATIONS</h2>
<p>You can make new bug reports, and view existing ones, through the web interface at &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dan Collins &lt;dcollins@cpan.org&gt;</li> <li>Mike.lifeguard &lt;lifeguard@cpan.org&gt;</li> <li>Alex Rowe &lt;alex.d.rowe@gmail.com&gt;</li> <li>Oleg Alexandrov &lt;oleg.alexandrov@gmail.com&gt;</li> <li>jmax.code &lt;jmax.code@gmail.com&gt;</li> <li>Stefan Petrea &lt;stefan.petrea@gmail.com&gt;</li> <li>kc2aei &lt;kc2aei@gmail.com&gt;</li> <li>bosborne@alum.mit.edu</li> <li>Brian Obio &lt;brianobio@gmail.com&gt;</li> <li>patch and bug report contributors</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by the MediaWiki::Bot team &lt;perlwikibot@googlegroups.com&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
