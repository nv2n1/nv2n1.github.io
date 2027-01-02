---
title: "SQL::Translator::Schema::Trigger(3)"
name: "sql-translator-schema-trigger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-schema-trigger/"
description: "SQL::Translator::Schema::Trigger – SQL::Translator trigger object"
---

<p>SQL::Translator::Schema::Trigger – SQL::Translator trigger object</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator::Schema::Trigger;
  my $trigger = SQL::Translator::Schema::Trigger-&gt;new(
    name                =&gt; 'foo',
    perform_action_when =&gt; 'before', # or after
    database_events     =&gt; [qw/update insert/], # also update, update_on, delete
    fields              =&gt; [],       # if event is "update"
    on_table            =&gt; 'foo',    # table name
    action              =&gt; '...',    # text of trigger
    schema              =&gt; $schema,  # Schema object
    scope               =&gt; 'row',    # or statement
  );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SQL::Translator::Schema::Trigger&quot; is the trigger object.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Object constructor.</p>

<pre>  my $trigger = SQL::Translator::Schema::Trigger-&gt;new;
</pre> <h3>perform_action_when</h3>
<p>Gets or sets whether the event happens &quot;before&quot; or &quot;after&quot; the &quot;database_event&quot;.</p>

<pre>  $trigger-&gt;perform_action_when('after');
</pre> <h3>database_event</h3>
<p>Obsolete please use database_events!</p> <h3>database_events</h3>
<p>Gets or sets the events that triggers the trigger.</p>

<pre>  my $ok = $trigger-&gt;database_events('insert');
</pre> <h3>fields</h3>
<p>Gets and set which fields to monitor for &quot;database_event&quot;.</p>

<pre>  $view-&gt;fields('id');
  $view-&gt;fields('id', 'name');
  $view-&gt;fields( 'id, name' );
  $view-&gt;fields( [ 'id', 'name' ] );
  $view-&gt;fields( qw[ id name ] );
  my @fields = $view-&gt;fields;
</pre> <h3>table</h3>
<p>Gets or set the table on which the trigger works, as a SQL::Translator::Schema::Table object. <br/> $trigger-&gt;table($triggered_table);</p> <h3>on_table</h3>
<p>Gets or set the table name on which the trigger works, as a string. <br/> $trigger-&gt;on_table('foo');</p> <h3>action</h3>
<p>Gets or set the action of the trigger.</p>

<pre>  $trigger-&gt;action(
      q[
        BEGIN
          select ...;
          update ...;
        END
      ]
  );
</pre> <h3>is_valid</h3>
<p>Determine whether the trigger is valid or not.</p>

<pre>  my $ok = $trigger-&gt;is_valid;
</pre> <h3>name</h3>
<p>Get or set the trigger's name.</p>

<pre>  my $name = $trigger-&gt;name('foo');
</pre> <h3>order</h3>
<p>Get or set the trigger's order.</p>

<pre>  my $order = $trigger-&gt;order(3);
</pre> <h3>scope</h3>
<p>Get or set the trigger's scope (row or statement).</p>

<pre>    my $scope = $trigger-&gt;scope('statement');
</pre> <h3>schema</h3>
<p>Get or set the trigger's schema object.</p>

<pre>  $trigger-&gt;schema( $schema );
  my $schema = $trigger-&gt;schema;
</pre> <h3>compare_arrays</h3>
<p>Compare two arrays.</p> <h3>equals</h3>
<p>Determines if this trigger is the same as another</p>

<pre>  my $is_identical = $trigger1-&gt;equals( $trigger2 );
</pre> <h2>AUTHORS</h2>
<p>Anonymous, Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
