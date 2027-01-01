---
title: "INN::ovsqlite_client(3)"
name: "inn-ovsqlite_client"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inn-ovsqlite_client/"
description: "INN::ovsqlite_client – Talk to ovsqlite-server from Perl"
---

<p>INN::ovsqlite_client – Talk to ovsqlite-server from Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use INN::ovsqlite_client qw(:all);
    my $client = INN::ovsqlite_client::-&gt;new(
        port =&gt; "/usr/local/news/run/ovsqlite.sock",
    );
    $client-&gt;search_group_all(
        groupname =&gt; "news.software.nntp",
        low       =&gt; 1,
        cols      =&gt; search_col_overview,
        errmsg    =&gt; my $errmsg,
        callback  =&gt; sub {
            my ($articles) = @_;
            foreach my $article (@{$articles}) {
                print $article-&gt;{overview};
            }
            1;
        },
    );
    defined($errmsg)
      and die "search_group_all: $errmsg";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;INN::ovsqlite_client&quot; implements the binary protocol used to communicate with the <b>ovsqlite-server</b> daemon. It offers one instance method for each request type plus convenience methods for those requests that need to be repeated. See <i>ovsqlite-private.h</i> for details.</p>
<p>Two examples of use within a Perl script are present in the <i>contrib</i> directory (<b>ovsqlite-dump</b> and <b>ovsqlite-undump</b>).</p> <h2>EXPORTS</h2>
<dl> 
<dt>tag :search_cols</dt> 
<dd>Flags to select what optional information the &quot;search_group&quot; method should return.</dd>
</dl> <dl> 
<dt>search_col_arrived</dt> 
 
<dt>search_col_expires</dt> 
 
<dt>search_col_token</dt> 
 
<dt>search_col_overview</dt> 

</dl> 
 <dl> 
<dt>tag :response_codes</dt> 
<dd>Success responses:</dd>
</dl> <dl> 
<dt>response_ok</dt> 
 
<dt>response_done</dt> 
 
<dt>response_groupinfo</dt> 
 
<dt>response_grouplist</dt> 
 
<dt>response_grouplist_done</dt> 
 
<dt>response_artinfo</dt> 
 
<dt>response_artlist</dt> 
 
<dt>response_artlist_done</dt> 

</dl> 

<p>Error responses:</p>
<dl> 
<dt>response_error</dt> 
 
<dt>response_sequence_error</dt> 
 
<dt>response_sql_error</dt> 
 
<dt>response_corrupted</dt> 
 
<dt>response_no_group</dt> 
 
<dt>response_no_article</dt> 
 
<dt>response_dup_article</dt> 
 
<dt>response_old_article</dt> 

</dl> <p>Fatal error responses:</p>
<dl> 
<dt>response_fatal</dt> 
 
<dt>response_bad_request</dt> 
 
<dt>response_oversized</dt> 
 
<dt>response_wrong_state</dt> 
 
<dt>response_wrong_version</dt> 
 
<dt>response_failed_auth</dt> 

</dl> 
 <dl> 
<dt>tag :all</dt> 
<dd>All of the above.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<pre>    $client = INN::ovsqlite_client::-&gt;new(
        path =&gt; $path,
        mode =&gt; $mode,         # optional, default 0 (read only)
    );
</pre>
<p>Croaks on failure.</p> <h2>METHODS</h2>
<p>All request methods return the response code and store any error message in the optional &quot;errmsg&quot; named argument.</p>
<p>Communication or protocol errors (as opposed to server errors) cause croaks.</p>
<dl> 
<dt>set_cutofflow</dt> 
<dd> <pre>    $code = $client-&gt;set_cutofflow(
        cutofflow  =&gt; $cutofflow,     # optional, default 0 (false)
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> </dd> 
<dt>add_group</dt> 
<dd> <pre>    $code = $client-&gt;add_group(
        groupname  =&gt; $groupname,
        low        =&gt; $low,
        high       =&gt; $high,
        flag_alias =&gt; $flag_alias,
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> </dd> 
<dt>get_groupinfo</dt> 
<dd> <pre>    $code = $client-&gt;get_groupinfo(
        groupname  =&gt; $groupname,
        low        =&gt; $low,           # optional output
        high       =&gt; $high,          # optional output
        count      =&gt; $count,         # optional output
        flag_alias =&gt; $flag_alias,    # optional output
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> </dd> 
<dt>delete_group</dt> 
<dd> <pre>    $code = $client-&gt;delete_group(
        groupname  =&gt; $groupname,
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> </dd> 
<dt>list_groups</dt> 
<dd> <pre>    $code = $client-&gt;list_groups(
        groupid    =&gt; $groupid,       # optional in/output, default 0
        readsize   =&gt; $readsize,      # optional, default 0x20000
        groups     =&gt; $groups,        # output
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> <p>&quot;$groups&quot; is set to a reference to an array of references to hashes with these keys:</p> </dd>
</dl> <dl> 
<dt>groupname</dt> 
 
<dt>low</dt> 
 
<dt>high</dt> 
 
<dt>count</dt> 
 
<dt>flag_alias</dt> 

</dl> 
 <dl> 
<dt>list_groups_all</dt> 
<dd> <pre>    $code = $client-&gt;list_groups_all(
        callback   =&gt; \&amp;callback,
        readsize   =&gt; $readsize,      # optional, default 0x20000
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> <p>This convenience method calls &quot;list_groups&quot; repeatedly to fetch information for all groups. The callback function is called with the <i>groups</i> array reference as the only argument. It should return a true value to keep iterating or a false value to terminate.</p> </dd> 
<dt>add_article</dt> 
<dd> <pre>    $code = $client-&gt;add_artice(
        groupname  =&gt; $groupname,
        artnum     =&gt; $artnum,
        token      =&gt; $token,
        arrived    =&gt; $arrived,       # optional, default 0
        expires    =&gt; $expires,       # optional, default 0
        overview   =&gt; $overview,
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> </dd> 
<dt>get_artinfo</dt> 
<dd> <pre>    $code = $client-&gt;get_artinfo(
        groupname  =&gt; $groupname,
        artnum     =&gt; $artnum,
        token      =&gt; $token,         # output
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> </dd> 
<dt>delete_article</dt> 
<dd> <pre>    $code = $client-&gt;delete_article(
        groupname  =&gt; $groupname,
        artnum     =&gt; $artnum,
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> </dd> 
<dt>search_group</dt> 
<dd> <pre>    $code = $client-&gt;search_group(
        groupname  =&gt; $groupname,
        low        =&gt; $low,
        high       =&gt; $high,          # optional
        cols       =&gt; $cols,          # optional, default 0x00
        readsize   =&gt; $readsize,      # optional, default 0x20000
        articles   =&gt; $articles,      # output
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> <p>&quot;$articles&quot; is set to a reference to an array of references to hashes with these keys:</p> </dd>
</dl> <dl> 
<dt>artnum</dt> 
 
<dt>arrived</dt> 
 
<dt>expires</dt> 
 
<dt>token</dt> 
 
<dt>overview</dt> 

</dl> 
 <dl> 
<dt>search_group_all</dt> 
<dd> <pre>    $code = $client-&gt;search_group_all(
        groupname  =&gt; $groupname,
        low        =&gt; $low,
        high       =&gt; $high,          # optional
        cols       =&gt; $cols,          # optional, default 0x00
        callback   =&gt; \&amp;callback,
        readsize   =&gt; $readsize,      # optional, default 0x20000
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> <p>This convenience methods calls &quot;search_group&quot; repeatedly to fetch information for all specified articles. The callback function is called with the <i>articles</i> array reference as the only argument. It should return a true value to keep iterating or a false value to terminate.</p> </dd> 
<dt>start_expire_group</dt> 
<dd> <pre>    $code = $client-&gt;start_expire_group(
        groupname  =&gt; $groupname,
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> </dd> 
<dt>expire_group</dt> 
<dd> <pre>    $code = $client-&gt;expire_group(
        groupname  =&gt; $groupname,
        artnums    =&gt; \@artnums,
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> <p>&quot;@artnums&quot; must be an array of article numbers.</p> </dd> 
<dt>finish_expire</dt> 
<dd> <pre>    $code = $client-&gt;finish_expire(
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> </dd> 
<dt>finish_expire_all</dt> 
<dd> <pre>    $code = $client-&gt;finish_expire_all(
        callback   =&gt; \&amp;callback,
        errmsg     =&gt; $errmsg,        # optional output
    );
    </pre> <p>This convenience method calls &quot;finish_expire&quot; repeatedly until done. The callback function is called with no arguments and should return a true value to keep iterating or a false value to terminate.</p> </dd>
</dl> <h2>HISTORY</h2>
<p>Initial implementation and documentation written by Bo Lindbergh for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-perl/">perl</a>(1), ovsqlite-server(8).</p>
