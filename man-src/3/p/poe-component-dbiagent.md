---
title: "POE::Component::DBIAgent(3)"
name: "poe-component-dbiagent"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-dbiagent/"
description: "POE::Component::DBIAgent – POE Component for running asynchronous DBI calls."
---

<p>POE::Component::DBIAgent – POE Component for running asynchronous DBI calls.</p> <h2>SYNOPSIS</h2>
<pre><code> sub _start {
    my ($self, $kernel, $heap) = @_[OBJECT, KERNEL, HEAP];
    $heap-&gt;{helper} = POE::Component::DBIAgent-&gt;new( DSN =&gt; [$dsn,
                                               $username,
                                               $password
                                              ],
                                       Queries =&gt; $self-&gt;make_queries,
                                       Count =&gt; 3,
                                       Debug =&gt; 1,
                                     );
        # Queries takes a hashref of the form:
        # { query_name =&gt; 'select blah from table where x = ?',
        #   other_query =&gt; 'select blah_blah from big_view',
        #   etc.
        # }
    $heap-&gt;{helper}-&gt;query(query_name =&gt;
                           { cookie =&gt; 'starting_query' },
                           session =&gt; 'get_row_from_dbiagent');
 }
 sub get_row_from_dbiagent {
    my ($kernel, $self, $heap, $row, $cookie) = @_[KERNEL, OBJECT, HEAP, ARG0, ARG1];
    if ($row ne 'EOF') {
 # {{{ PROCESS A ROW
        #row is a listref of columns
 # }}} PROCESS A ROW
    } else {
 # {{{ NO MORE ROWS
        #cleanup code here
 # }}} NO MORE ROWS
    }
 }</code></pre><h2>DESCRIPTION</h2>
<p>DBIAgent is your answer to non-blocking DBI in POE.</p>
<p>It fires off a configurable number child processes (defaults to 3) and feeds database queries to it via two-way pipe (or sockets ... however POE::Component::Wheel::Run is able to manage it). The primary method is &quot;query&quot;.</p> <h3>Usage</h3>
<p>After initializing a DBIAgent and storing it in a session's heap, one executes a &quot;query&quot; (or &quot;query_slow&quot;) with the query name, destination session (name or id) and destination state (as well as any query parameters, optionally) as arguments. As each row of data comes back from the query, the destination state (in the destination session) is invoked with that row of data in its $_[ARG0] slot. When there are no more rows to return, the data in $_[ARG0] is the string 'EOF'.</p>
<p>Not EVERY query should run through the DBIAgent. If you need to run a short lookup from within a state, sometimes it can be a hassle to have to define a whole separate state to receive its value, and resume processing from there.. The determining factor, of course, is how long your query will take to execute. If you are trying to retrieve one row from a properly indexed table, use &quot;$dbh-&gt;selectrow_array()&quot;. If there's a join involved, or multiple rows, or a view, you probably want to use DBIAgent. If it's a longish query and startup costs (time) don't matter to you, go ahead and do it inline.. but remember the whole of your program suspends waiting for the result. If startup costs DO matter, use DBIAgent.</p> <h3>Return Values</h3>
<p>The destination state in the destination session (specified in the call to &quot;query()&quot;) will receive the return values from the query in its $_[ARG0] parameter. DBIAgent invokes DBI's &quot;fetch&quot; method internally, so the value will be a reference to an array. If your query returns multiple rows, then your state will be invoked multiple times, once per row. <b>ADDITIONALLY</b>, your state will be called one time with $_[ARG0] containing the string 'EOF'. 'EOF' is returned <i>even</i> <i>if the query doesn't return any other rows</i>. This is also what to expect for DML (INSERT, UPDATE, DELETE) queries. A way to utilise this might be as follows:</p>

<pre> sub some_state {
     #...
     if ($enough_values_to_begin_updating) {
         $heap-&gt;{dbiagent}-&gt;query(update_values_query =&gt;
                                  this_session =&gt;
                                  update_next_value =&gt;
                                  shift @{$heap-&gt;{values_to_be_updated}}
                                 );
     }
 }
 sub update_next_value {
     my ($self, $heap) = @_[OBJECT, HEAP];
     # we got 'EOF' in ARG0 here but we don't care... we know that an
     # update has been executed.
     for (1..3) {               # Do three at a time!
         my $value;
         last unless defined ($value = shift @{$heap-&gt;{values_to_be_updated}});
         $heap-&gt;{dbiagent}-&gt;query(update_values =&gt;
                                  this_session =&gt;
                                  update_next_value =&gt;
                                  $value
                                 );
     }
 }
</pre> <h3><b>new()</b></h3>
<p>Creating an instance creates a POE::Session to manage communication with the Helper processes. Queue management is transparent and automatic. The constructor is named &quot;new()&quot; (surprised, eh? Yeah, me too). The parameters are as follows:</p>
<dl> 
<dt>DSN</dt> 
<dd>An arrayref of parameters to pass to DBI-&gt;connect (usually a dsn, username, and password).</dd> 
<dt>Queries</dt> 
<dd>A hashref of the form Query_Name =&gt; &quot;$SQL&quot;. For example:  <pre> {
   sysdate =&gt; &quot;select sysdate from dual&quot;,
   employee_record =&gt; &quot;select * from emp where id = ?&quot;,
   increase_inventory =&gt; &quot;update inventory
                          set count = count + ?
                          where item_id = ?&quot;,
 }
    </pre> <p>As the example indicates, DBI placeholders are supported, as are DML statements.</p> </dd> 
<dt>Count</dt> 
<dd>The number of helper processes to spawn. Defaults to 3. The optimal value for this parameter will depend on several factors, such as: how many different queries your program will be running, how much RAM you have, how often you run queries, and most importantly, how many queries you intend to run <i>simultaneously</i>.</dd> 
<dt>ErrorState</dt> 
<dd>An listref containing a session and event name to receive error messages from the DBI. The message arrives in ARG0.</dd>
</dl> <h3>query(<i></i><i>$query_name</i><i></i>, [ \%args, ] <i></i><i>$session</i><i></i>, <i></i><i>$state</i><i></i>, [ <i></i><i>@parameters</i><i></i> ])</h3>
<p>The &quot;query()&quot; method takes at least three parameters, plus any bind values for the specific query you are executing.</p>
<dl> 
<dt>$query_name</dt> 
<dd>This parameter must be one of the keys to the Queries hashref you passed to the constructor. It is used to indicate which query you wish to execute.</dd> 
<dt>\%args</dt> 
<dd>This is an OPTIONAL hashref of arguments to pass to the query. <p>Currently supported arguments:</p> </dd>
</dl> <dl> 
<dt>hash</dt> 
<dd>Return rows hash references instead of array references.</dd> 
<dt>cookie</dt> 
<dd>A cookie to pass to this query. This is passed back unchanged to the destination state in $_[ARG1]. Can be any scalar (including references, and even POE postbacks, so be careful!). You can use this as an identifier if you have one destination state handling multiple different queries or sessions.</dd> 
<dt>delay</dt> 
<dd>Insert a 1ms delay between each row of output. <p>I know what you're thinking: &quot;WHY would you want to slow down query responses?!?!?&quot; It has to do with CONCURRENCY. When a response (finally) comes in from the agent after running the query, it floods the input channel with response data. This has the effect of monopolizing POE's attention, so that any other handles (network sockets, pipes, file descriptors) keep getting pushed further back on the queue, and to all other processes EXCEPT the agent, your POE program looks hung for the amount of time it takes to process all of the incoming query data.</p> <p>So, we insert 1ms of time via Time::HiRes's &quot;usleep&quot; function. In human terms, this is essentially negligible. But it is just enough time to allow competing handles (sockets, files) to trigger &quot;select()&quot;, and get handled by the POE::Kernel, in situations where concurrency has priority over transfer rate.</p> <p>Naturally, the Time::HiRes module is required for this functionality. If Time::HiRes is not installed, the delay is ignored.</p> </dd> 
<dt>group</dt> 
<dd>Sends the return event back when &quot;group&quot; rows are retrieved from the database, to avoid event spam when selecting lots of rows. NB: using group means that $row will be an arrayref of rows, not just a single row.</dd>
</dl> 
<dl> 
<dt>$session, $state</dt> 
<dd>These parameters indicate the POE state that is to receive the data returned from the database. The state indicated will receive the data in its $_[ARG0] parameter. <i>PLEASE</i> make sure this is a valid state, otherwise you will spend a LOT of time banging your head against the wall wondering where your query data is.</dd> 
<dt>@parameters</dt> 
<dd>These are any parameters your query requires. <b>WARNING:</b> You must supply exactly as many parameters as your query has placeholders! This means that if your query has NO placeholders, then you should pass NO extra parameters to &quot;query&quot;. <p>Suggestions to improve this syntax are welcome.</p> </dd>
</dl> <h3><b>finish()</b></h3>
<p>The &quot;finish()&quot; method tells DBIAgent that the program is finished sending queries. DBIAgent will shut its helpers down gracefully after they complete any pending queries. If there are no pending queries, the DBIAgent will shut down immediately.</p> <h2>NOTES</h2>
<ul> <li>Error handling is practically non-existent.</li> <li>The calling syntax is still pretty weak... but improving. We may eventually add an optional attributes hash so that each query can be called with its own individual characteristics.</li> <li>I might eventually want to support returning hashrefs, if there is any demand.</li> <li>Every query is prepared at Helper startup. This could potentially be pretty expensive. Perhaps a cached or deferred loading might be better? This is considering that not every helper is going to run every query, especially if you have a lot of miscellaneous queries.</li>
</ul>
<p>Suggestions welcome! Diffs <i>more</i> welcome! :-)</p> <h2>AUTHOR</h2>
<p>This module has been fine-tuned and packaged by Rob Bloodgood &lt;robb@empire2.com&gt;. However, most of the queuing code originated with Fletch &lt;fletch@phydeaux.org&gt;, either directly or via his ideas. Thank you for making this module a reality, Fletch!</p>
<p>However, I own all of the bugs.</p>
<p>This module is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
