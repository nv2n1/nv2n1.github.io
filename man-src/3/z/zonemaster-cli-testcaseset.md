---
title: "Zonemaster::CLI::TestCaseSet(3)"
name: "zonemaster-cli-testcaseset"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-cli-testcaseset/"
description: "Zonemaster::CLI::TestCaseSet represents a mutable selection of test cases, together with an immutable schema defining available test modules and their associated test cases."
---

<pre>    Zonemaster::CLI::TestCaseSet - Manage and modify Zonemaster test case selections
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Zonemaster::CLI::TestCaseSet;
    # Define the names of the available test modules and their test cases
    my $schema = {
        alpha =&gt; [qw( alpha01 alpha02 alpha03 )],
        beta  =&gt; [qw( beta01 beta02 )],
    };
    # Construct an initial selection of test cases
    my $selection = Zonemaster::CLI::TestCaseSet-&gt;new(
        [qw( alpha01 alpha02 alpha03 beta01 )],
        $schema,
    );
    # Parse and apply a modifier expression
    my @modifiers = Zonemaster::CLI::TestCaseSet-&gt;parse_modifier_expr( '-alpha+alpha02' );
    while ( @modifiers ) {
        my ( $op, $term ) = splice @modifiers, 0, 2;
        $selection-&gt;apply_modifier( $op, $term )
          or die "Error: Unrecognized term '$term'.\n";
    }
    # Output final test case selection
    print join( ' ', $selection-&gt;to_list );    # alpha02 beta01</code></pre><h2>DESCRIPTION</h2>
<p>Zonemaster::CLI::TestCaseSet represents a mutable selection of test cases, together with an immutable schema defining available test modules and their associated test cases.</p>
<p>The schema is defined as a mapping of test module names to their associated test case names.</p>
<p>The selection can be adjusted using modifier expressions.</p> <h3>MODIFIER EXPRESSIONS</h3>
<p>A modifier expression describes a change to the current selection. Expressions combine terms using operators, e.g., '-alpha+alpha02'.</p>
<p>These operators are supported:</p>
<dl> 
<dt>'+' (union)</dt> 
<dd>Add test cases to the current selection. The set of test cases to add is the expansion of $term.</dd> 
<dt>'-' (difference)</dt> 
<dd>Remove test cases from the current selection. The set of test cases to remove is the expansion of $term.</dd> 
<dt>'' (replace)</dt> 
<dd>Replace the current selection. The new selection is the set of test cases expanded from $term.</dd>
</dl>
<p>Terms expand into sets of test cases in one of three ways:</p>
<dl> 
<dt>&quot;all&quot;</dt> 
<dd>Expands to all available test cases defined by the schema.</dd> 
<dt>Test module name</dt> 
<dd>Expands to all test cases associated with the test module.</dd> 
<dt>Test case name</dt> 
<dd>Expands directly to the specified test case itself. Test cases may be specified plainly (e.g., &quot;Case10&quot;) or fully qualified (module/testcase, e.g., &quot;Case/Case10&quot;).</dd>
</dl>
<p>Term matching is case-insensitive.</p> <h2>CONSTRUCTORS</h2> <h3>new( $selection, $schema )</h3>
<p>Construct a new TestCaseSet object.</p>
<dl> 
<dt>$selection (arrayref)</dt> 
<dd>Initial selection of test case names.</dd> 
<dt>$schema (hashref)</dt> 
<dd>A hash mapping test module names to arrays of their associated test case names.</dd>
</dl>
<p>Dies if: - Any test case name in $schema is repeated. - $selection contains names not found in $schema.</p> <h2>CLASS METHODS</h2>
<p>parse_modifier_expr( $modifier_expr )</p>
<p>Parse a string containing a modifier expression and returns a list of alternating operators and terms.</p>
<p>The returned list always starts with an operator.</p>
<p>For example, parsing '-alpha+beta02' returns:</p>

<pre>    ('-', 'alpha', '+', 'beta02')
</pre> <h2>INSTANCE METHODS</h2> <h3>apply_modifier( $operator, $term )</h3>
<p>Update the selection using the given operator and term.</p>
<p>Returns true if successful, or false if the term could not be expanded based on the schema.</p>
<p>Dies if the operator is invalid.</p>
<p><i>Example:</i></p>

<pre>    $selection-&gt;apply_modifier('+', 'beta') 
        or die &quot;Unrecognized term&quot;;
</pre> <h3>to_list</h3>
<p>Return a lowercase list of the currently selected test case names.</p>
