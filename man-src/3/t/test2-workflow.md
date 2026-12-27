---
title: "Test2::Workflow(3)"
name: "test2-workflow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-workflow/"
description: "Test2::Workflow – A test workflow is a way of structuring tests using composable units."
---

<p>Test2::Workflow – A test workflow is a way of structuring tests using composable units.</p> <h2>DESCRIPTION</h2>
<p>A test workflow is a way of structuring tests using composable units. A well known example of a test workflow is RSPEC &lt;http://rspec.info/&gt;. RSPEC is implemented using Test2::Workflow in Test2::Tools::Spec along with several extensions.</p> <h2>IMPORTANT CONCEPTS</h2> <h3>BUILD</h3>
<p>Test2::Workflow::Build</p>
<p>A Build is used to compose tasks. Usually a build object is pushed to the stack before running code that adds tasks to the build. Once the build sub is complete the build is popped and returned. Usually a build is converted into a root task or task group.</p> <h3>RUNNER</h3>
<p>Test2::Workflow::Runner</p>
<p>A runner takes the composed tasks and executes them in the proper order.</p> <h3>TASK</h3>
<p>Test2::Workflow::Task</p>
<p>A task is a unit of work to accomplish. There are 2 main types of task.</p>
<p><i>ACTION</i></p>
<p>An action is the most simple unit used in composition. An action is essentially a name and a codeblock to run.</p>
<p><i>GROUP</i></p>
<p>A group is a task that is composed of other tasks.</p> <h2>EXPORTS</h2>
<p>All exports are optional, you must request the ones you want.</p>
<dl> 
<dt>$parsed = parse_args(args =&gt; \@args)</dt> 
 
<dt>$parsed = parse_args(args =&gt; \@args, level =&gt; $L)</dt> 
 
<dt>$parsed = parse_args(args =&gt; \@args, caller =&gt; [caller($L)])</dt> 
<dd>This will parse a &quot;typical&quot; task builders arguments. The @args array MUST contain a name (plain scalar containing text) and also a single CODE reference. The @args array MAY also contain any quantity of line numbers or hashrefs. The resulting data structure will be a single hashref with all the provided hashrefs squashed together, and the 'name', 'code', 'lines' and 'frame' keys set from other arguments.  <pre>    {
        # All hashrefs from @args get squashed together:
        %squashed_input_hashref_data,
        # @args must have exactly 1 plaintext scalar that is not a number, it
        # is considered the name:
        name =&gt; 'name from input args'
        # Integer values are treated as line numbers
        lines =&gt; [ 35, 44 ],
        # Exactly 1 coderef must be provided in @args:
        code =&gt; \&amp;some_code,
        # 'frame' contains the 'caller' data. This may be passed in directly,
        # obtained from the 'level' parameter, or automatically deduced.
        frame =&gt; ['A::Package', 'a_file.pm', 42, ...],
    }
    </pre> </dd> 
<dt>$build = init_root($pkg, %args)</dt> 
<dd>This will initialize (or return the existing) a build for the specified package. %args get passed into the Test2::Workflow::Build constructor. This uses the following defaults (which can be overridden using %args):  <pre>    name    =&gt; $pkg,
    flat    =&gt; 1,
    iso     =&gt; 0,
    async   =&gt; 0,
    is_root =&gt; 1,
    </pre> <p>Note that %args is completely ignored if the package build has already been initialized.</p> </dd> 
<dt>$build = root_build($pkg)</dt> 
<dd>This will return the root build for the specified package.</dd> 
<dt>$build = <b>current_build()</b></dt> 
<dd>This will return the build currently at the top of the build stack (or undef).</dd> 
<dt>$build = build($name, \%params, sub { ... })</dt> 
<dd>This will push a new build object onto the build stash then run the provided codeblock. Once the codeblock has finished running the build will be popped off the stack and returned. <p>See parse_args() for details about argument processing.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Test2::Tools::Spec</dt> 
<dd>Test2::Tools::Spec is an implementation of RSPEC using this library.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Workflow can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
