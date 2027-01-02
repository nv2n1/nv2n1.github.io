---
title: "MooseX::Types::Structured(3)"
name: "moosex-types-structured"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-structured/"
description: "MooseX::Types::Structured – Structured Type Constraints for Moose"
---

<p>MooseX::Types::Structured – Structured Type Constraints for Moose</p> <h2>VERSION</h2>
<p>version 0.36</p> <h2>SYNOPSIS</h2>
<p>The following is example usage for this module.</p><pre><code>    package Person;
    use Moose;
    use MooseX::Types::Moose qw(Str Int HashRef);
    use MooseX::Types::Structured qw(Dict Tuple Optional);
    ## A name has a first and last part, but middle names are not required
    has name =&gt; (
        isa=&gt;Dict[
            first =&gt; Str,
            last =&gt; Str,
            middle =&gt; Optional[Str],
        ],
    );
    ## description is a string field followed by a HashRef of tagged data.
    has description =&gt; (
      isa=&gt;Tuple[
        Str,
        Optional[HashRef],
     ],
    );
    ## Remainder of your class attributes and methods</code></pre><p>Then you can instantiate this class with something like:</p><pre><code>    my $john = Person-&gt;new(
        name =&gt; {
            first =&gt; 'John',
            middle =&gt; 'James'
            last =&gt; 'Napiorkowski',
        },
        description =&gt; [
            'A cool guy who loves Perl and Moose.', {
                married_to =&gt; 'Vanessa Li',
                born_in =&gt; 'USA',
            };
        ]
    );</code></pre><p>Or with:</p><pre><code>    my $vanessa = Person-&gt;new(
        name =&gt; {
            first =&gt; 'Vanessa',
            last =&gt; 'Li'
        },
        description =&gt; ['A great student!'],
    );</code></pre><p>But all of these would cause a constraint error for the "name" attribute:</p><pre><code>    ## Value for 'name' not a HashRef
    Person-&gt;new( name =&gt; 'John' );
    ## Value for 'name' has incorrect hash key and missing required keys
    Person-&gt;new( name =&gt; {
        first_name =&gt; 'John'
    });
    ## Also incorrect keys
    Person-&gt;new( name =&gt; {
        first_name =&gt; 'John',
        age =&gt; 39,
    });
    ## key 'middle' incorrect type, should be a Str not a ArrayRef
    Person-&gt;new( name =&gt; {
        first =&gt; 'Vanessa',
        middle =&gt; [1,2],
        last =&gt; 'Li',
    });</code></pre><p>And these would cause a constraint error for the "description" attribute:</p><pre><code>    ## Should be an ArrayRef
    Person-&gt;new( description =&gt; 'Hello I am a String' );
    ## First element must be a string not a HashRef.
    Person-&gt;new (description =&gt; [{
        tag1 =&gt; 'value1',
        tag2 =&gt; 'value2'
    }]);</code></pre><p>Please see the test cases for more examples.</p><h2>DESCRIPTION</h2>
<p>A structured type constraint is a standard container Moose type constraint, such as an &quot;ArrayRef&quot; or &quot;HashRef&quot;, which has been enhanced to allow you to explicitly name all the allowed type constraints inside the structure. The generalized form is:</p>

<pre>    TypeConstraint[@TypeParameters or %TypeParameters]
</pre>
<p>Where &quot;TypeParameters&quot; is an array reference or hash references of Moose::Meta::TypeConstraint objects.</p>
<p>This type library enables structured type constraints. It is built on top of the MooseX::Types library system, so you should review the documentation for that if you are not familiar with it.</p> <h3>Comparing Parameterized types to Structured types</h3>
<p>Parameterized constraints are built into core Moose and you are probably already familiar with the type constraints &quot;HashRef&quot; and &quot;ArrayRef&quot;. Structured types have similar functionality, so their syntax is likewise similar. For example, you could define a parameterized constraint like:</p>

<pre>    subtype ArrayOfInts,
     as ArrayRef[Int];
</pre>
<p>which would constrain a value to something like [1,2,3,...] and so on. On the other hand, a structured type constraint explicitly names all it's allowed 'internal' type parameter constraints. For the example:</p>

<pre>    subtype StringFollowedByInt,
     as Tuple[Str,Int];
</pre>
<p>would constrain its value to things like &quot;['hello', 111]&quot; but &quot;['hello', 'world']&quot; would fail, as well as &quot;['hello', 111, 'world']&quot; and so on. Here's another example:</p>

<pre>        package MyApp::Types;
    use MooseX::Types -declare [qw(StringIntOptionalHashRef)];
    use MooseX::Types::Moose qw(Str Int);
    use MooseX::Types::Structured qw(Tuple Optional);
    subtype StringIntOptionalHashRef,
     as Tuple[
        Str, Int,
        Optional[HashRef]
     ];
</pre>
<p>This defines a type constraint that validates values like:</p>

<pre>    ['Hello', 100, {key1 =&gt; 'value1', key2 =&gt; 'value2'}];
    ['World', 200];
</pre>
<p>Notice that the last type constraint in the structure is optional. This is enabled via the helper &quot;Optional&quot; type constraint, which is a variation of the core Moose type constraint &quot;Maybe&quot;. The main difference is that &quot;Optional&quot; type constraints are required to validate if they exist, while &quot;Maybe&quot; permits undefined values. So the following example would not validate:</p>

<pre>    StringIntOptionalHashRef-&gt;validate(['Hello Undefined', 1000, undef]);
</pre>
<p>Please note the subtle difference between undefined and null. If you wish to allow both null and undefined, you should use the core Moose &quot;Maybe&quot; type constraint instead:</p>

<pre>    package MyApp::Types;
    use MooseX::Types -declare [qw(StringIntMaybeHashRef)];
    use MooseX::Types::Moose qw(Str Int Maybe);
    use MooseX::Types::Structured qw(Tuple);
    subtype StringIntMaybeHashRef,
     as Tuple[
        Str, Int, Maybe[HashRef]
     ];
</pre>
<p>This would validate the following:</p>

<pre>    ['Hello', 100, {key1 =&gt; 'value1', key2 =&gt; 'value2'}];
    ['World', 200, undef];
    ['World', 200];
</pre>
<p>Structured constraints are not limited to arrays. You can define a structure against a &quot;HashRef&quot; with the &quot;Dict&quot; type constraint as in this example:</p>

<pre>    subtype FirstNameLastName,
     as Dict[
        firstname =&gt; Str,
        lastname =&gt; Str,
     ];
</pre>
<p>This would constrain a &quot;HashRef&quot; that validates something like:</p>

<pre>    {firstname =&gt; 'Christopher', lastname =&gt; 'Parsons'};
</pre>
<p>but all the following would fail validation:</p>

<pre>    ## Incorrect keys
    {first =&gt; 'Christopher', last =&gt; 'Parsons'};
    ## Too many keys
    {firstname =&gt; 'Christopher', lastname =&gt; 'Parsons', middlename =&gt; 'Allen'};
    ## Not a HashRef
    ['Christopher', 'Parsons'];
</pre>
<p>These structures can be as simple or elaborate as you wish. You can even combine various structured, parameterized and simple constraints all together:</p>

<pre>    subtype Crazy,
     as Tuple[
        Int,
        Dict[name=&gt;Str, age=&gt;Int],
        ArrayRef[Int]
     ];
</pre>
<p>Which would match:</p>

<pre>    [1, {name=&gt;'John', age=&gt;25},[10,11,12]];
</pre>
<p>Please notice how the type parameters can be visually arranged to your liking and to improve the clarity of your meaning. You don't need to run then altogether onto a single line. Additionally, since the &quot;Dict&quot; type constraint defines a hash constraint, the key order is not meaningful. For example:</p>

<pre>    subtype AnyKeyOrder,
      as Dict[
        key1=&gt;Int,
        key2=&gt;Str,
        key3=&gt;Int,
     ];
</pre>
<p>Would validate both:</p>

<pre>    {key1 =&gt; 1, key2 =&gt; &quot;Hi!&quot;, key3 =&gt; 2};
    {key2 =&gt; &quot;Hi!&quot;, key1 =&gt; 100, key3 =&gt; 300};
</pre>
<p>As you would expect, since underneath it's just a plain old Perl hash at work.</p> <h3>Alternatives</h3>
<p>You should exercise some care as to whether or not your complex structured constraints would be better off contained by a real object as in the following example:</p>

<pre>    package MyApp::MyStruct;
    use Moose;
    ## lazy way to make a bunch of attributes
    has $_ for qw(full_name age_in_years);
    package MyApp::MyClass;
    use Moose;
    has person =&gt; (isa =&gt; 'MyApp::MyStruct');
    my $instance = MyApp::MyClass-&gt;new(
        person=&gt;MyApp::MyStruct-&gt;new(
            full_name =&gt; 'John',
            age_in_years =&gt; 39,
        ),
    );
</pre>
<p>This method may take some additional time to set up but will give you more flexibility. However, structured constraints are highly compatible with this method, granting some interesting possibilities for coercion. Try:</p>

<pre>    package MyApp::MyClass;
    use Moose;
    use MyApp::MyStruct;
    ## It's recommended your type declarations live in a separate class in order
    ## to promote reusability and clarity.  Inlined here for brevity.
    use MooseX::Types::DateTime qw(DateTime);
    use MooseX::Types -declare [qw(MyStruct)];
    use MooseX::Types::Moose qw(Str Int);
    use MooseX::Types::Structured qw(Dict);
    ## Use class_type to create an ISA type constraint if your object doesn't
    ## inherit from Moose::Object.
    class_type 'MyApp::MyStruct';
    ## Just a shorter version really.
    subtype MyStruct,
     as 'MyApp::MyStruct';
    ## Add the coercions.
    coerce MyStruct,
     from Dict[
        full_name=&gt;Str,
        age_in_years=&gt;Int
     ], via {
        MyApp::MyStruct-&gt;new(%$_);
     },
     from Dict[
        lastname=&gt;Str,
        firstname=&gt;Str,
        dob=&gt;DateTime
     ], via {
        my $name = $_-&gt;{firstname} .' '. $_-&gt;{lastname};
        my $age = DateTime-&gt;now - $_-&gt;{dob};
        MyApp::MyStruct-&gt;new(
            full_name=&gt;$name,
            age_in_years=&gt;$age-&gt;years,
        );
     };
    has person =&gt; (isa=&gt;MyStruct);
</pre>
<p>This would allow you to instantiate with something like:</p>

<pre>    my $obj = MyApp::MyClass-&gt;new( person =&gt; {
        full_name=&gt;'John Napiorkowski',
        age_in_years=&gt;39,
    });
</pre>
<p>Or even:</p>

<pre>    my $obj = MyApp::MyClass-&gt;new( person =&gt; {
        lastname=&gt;'John',
        firstname=&gt;'Napiorkowski',
        dob=&gt;DateTime-&gt;new(year=&gt;1969),
    });
</pre>
<p>If you are not familiar with how coercions work, check out the Moose cookbook entry Moose::Cookbook::Recipe5 for an explanation. The section &quot;Coercions&quot; has additional examples and discussion.</p> <h3>Subtyping a Structured type constraint</h3>
<p>You need to exercise some care when you try to subtype a structured type as in this example:</p>

<pre>    subtype Person,
     as Dict[name =&gt; Str];
    subtype FriendlyPerson,
     as Person[
        name =&gt; Str,
        total_friends =&gt; Int,
     ];
</pre>
<p>This will actually work BUT you have to take care that the subtype has a structure that does not contradict the structure of it's parent. For now the above works, but I will clarify the syntax for this at a future point, so it's recommended to avoid (should not really be needed so much anyway). For now this is supported in an EXPERIMENTAL way. Your thoughts, test cases and patches are welcomed for discussion. If you find a good use for this, please let me know.</p> <h3>Coercions</h3>
<p>Coercions currently work for 'one level' deep. That is you can do:</p>

<pre>    subtype Person,
     as Dict[
        name =&gt; Str,
        age =&gt; Int
    ];
    subtype Fullname,
     as Dict[
        first =&gt; Str,
        last =&gt; Str
     ];
    coerce Person,
     ## Coerce an object of a particular class
     from BlessedPersonObject, via {
        +{
            name=&gt;$_-&gt;name,
            age=&gt;$_-&gt;age,
        };
     },
     ## Coerce from [$name, $age]
     from ArrayRef, via {
        +{
            name=&gt;$_-&gt;[0],
            age=&gt;$_-&gt;[1],
        },
     },
     ## Coerce from {fullname=&gt;{first=&gt;...,last=&gt;...}, dob=&gt;$DateTimeObject}
     from Dict[fullname=&gt;Fullname, dob=&gt;DateTime], via {
        my $age = $_-&gt;dob - DateTime-&gt;now;
        my $firstn = $_-&gt;{fullname}-&gt;{first};
        my $lastn = $_-&gt;{fullname}-&gt;{last}
        +{
            name =&gt; $_-&gt;{fullname}-&gt;{first} .' '. ,
            age =&gt;$age-&gt;years
        }
     };
</pre>
<p>And that should just work as expected. However, if there are any 'inner' coercions, such as a coercion on &quot;Fullname&quot; or on &quot;DateTime&quot;, that coercion won't currently get activated.</p>
<p>Please see the test <i>07-coerce.t</i> for a more detailed example. Discussion on extending coercions to support this welcome on the Moose development channel or mailing list.</p> <h3>Recursion</h3>
<p>Newer versions of MooseX::Types support recursive type constraints. That is you can include a type constraint as a contained type constraint of itself. For example:</p>

<pre>    subtype Person,
     as Dict[
         name=&gt;Str,
         friends=&gt;Optional[
             ArrayRef[Person]
         ],
     ];
</pre>
<p>This would declare a &quot;Person&quot; subtype that contains a name and an optional &quot;ArrayRef&quot; of &quot;Person&quot;s who are friends as in:</p>

<pre>    {
        name =&gt; 'Mike',
        friends =&gt; [
            { name =&gt; 'John' },
            { name =&gt; 'Vincent' },
            {
                name =&gt; 'Tracey',
                friends =&gt; [
                    { name =&gt; 'Stephenie' },
                    { name =&gt; 'Ilya' },
                ],
            },
        ],
    };
</pre>
<p>Please take care to make sure the recursion node is either &quot;Optional&quot;, or declare a union with an non-recursive option such as:</p>

<pre>    subtype Value
     as Tuple[
         Str,
         Str|Tuple,
     ];
</pre>
<p>Which validates:</p>

<pre>    [
        'Hello', [
            'World', [
                'Is', [
                    'Getting',
                    'Old',
                ],
            ],
        ],
    ];
</pre>
<p>Otherwise you will define a subtype that is impossible to validate since it is infinitely recursive. For more information about defining recursive types, please see the documentation in MooseX::Types and the test cases.</p> <h2>TYPE CONSTRAINTS</h2>
<p>This type library defines the following constraints.</p> <h3>Tuple[@constraints]</h3>
<p>This defines an ArrayRef based constraint which allows you to validate a specific list of contained constraints. For example:</p>

<pre>    Tuple[Int,Str]; ## Validates [1,'hello']
    Tuple[Str|Object, Int]; ## Validates ['hello', 1] or [$object, 2]
</pre>
<p>The Values of @constraints should ideally be MooseX::Types declared type constraints. We do support 'old style' Moose string based constraints to a limited degree but these string type constraints are considered deprecated. There will be limited support for bugs resulting from mixing string and MooseX::Types in your structures. If you encounter such a bug and really need it fixed, we will required a detailed test case at the minimum.</p> <h3>Dict[%constraints]</h3>
<p>This defines a HashRef based constraint which allowed you to validate a specific hashref. For example:</p>

<pre>    Dict[name=&gt;Str, age=&gt;Int]; ## Validates {name=&gt;'John', age=&gt;39}
</pre>
<p>The keys in %constraints follow the same rules as @constraints in the above section.</p> <h3>Map[ $key_constraint, $value_constraint ]</h3>
<p>This defines a &quot;HashRef&quot;-based constraint in which both the keys and values are required to meet certain constraints. For example, to map hostnames to IP addresses, you might say:</p>

<pre>  Map[ HostName, IPAddress ]
</pre>
<p>The type constraint would only be met if every key was a valid &quot;HostName&quot; and every value was a valid &quot;IPAddress&quot;.</p> <h3>Optional[$constraint]</h3>
<p>This is primarily a helper constraint for &quot;Dict&quot; and &quot;Tuple&quot; type constraints. What this allows is for you to assert that a given type constraint is allowed to be null (but NOT undefined). If the value is null, then the type constraint passes but if the value is defined it must validate against the type constraint. This makes it easy to make a Dict where one or more of the keys doesn't have to exist or a tuple where some of the values are not required. For example:</p>

<pre>    subtype Name() =&gt; as Dict[
        first=&gt;Str,
        last=&gt;Str,
        middle=&gt;Optional[Str],
    ];
</pre>
<p>...creates a constraint that validates against a hashref with the keys 'first' and 'last' being strings and required while an optional key 'middle' is must be a string if it appears but doesn't have to appear. So in this case both the following are valid:</p>

<pre>    {first=&gt;'John', middle=&gt;'James', last=&gt;'Napiorkowski'}
    {first=&gt;'Vanessa', last=&gt;'Li'}
</pre>
<p>If you use the &quot;Maybe&quot; type constraint instead, your values will also validate against &quot;undef&quot;, which may be incorrect for you.</p> <h2>EXPORTABLE SUBROUTINES</h2>
<p>This type library makes available for export the following subroutines</p> <h3>slurpy</h3>
<p>Structured type constraints by their nature are closed; that is validation will depend on an exact match between your structure definition and the arguments to be checked. Sometimes you might wish for a slightly looser amount of validation. For example, you may wish to validate the first 3 elements of an array reference and allow for an arbitrary number of additional elements. At first thought you might think you could do it this way:</p>

<pre>    #  I want to validate stuff like: [1,&quot;hello&quot;, $obj, 2,3,4,5,6,...]
    subtype AllowTailingArgs,
     as Tuple[
       Int,
       Str,
       Object,
       ArrayRef[Int],
     ];
</pre>
<p>However what this will actually validate are structures like this:</p>

<pre>    [10,&quot;Hello&quot;, $obj, [11,12,13,...] ]; # Notice element 4 is an ArrayRef
</pre>
<p>In order to allow structured validation of, &quot;and then some&quot;, arguments, you can use the &quot;slurpy&quot; method against a type constraint. For example:</p>

<pre>    use MooseX::Types::Structured qw(Tuple slurpy);
    subtype AllowTailingArgs,
     as Tuple[
       Int,
       Str,
       Object,
       slurpy ArrayRef[Int],
     ];
</pre>
<p>This will now work as expected, validating ArrayRef structures such as:</p>

<pre>    [1,&quot;hello&quot;, $obj, 2,3,4,5,6,...]
</pre>
<p>A few caveats apply. First, the slurpy type constraint must be the last one in the list of type constraint parameters. Second, the parent type of the slurpy type constraint must match that of the containing type constraint. That means that a &quot;Tuple&quot; can allow a slurpy &quot;ArrayRef&quot; (or children of &quot;ArrayRef&quot;s, including another &quot;Tuple&quot;) and a &quot;Dict&quot; can allow a slurpy &quot;HashRef&quot; (or children/subtypes of HashRef, also including other &quot;Dict&quot; constraints).</p>
<p>Please note the technical way this works 'under the hood' is that the slurpy keyword transforms the target type constraint into a coderef. Please do not try to create your own custom coderefs; always use the slurpy method. The underlying technology may change in the future but the slurpy keyword will be supported.</p> <h2>ERROR MESSAGES</h2>
<p>Error reporting has been improved to return more useful debugging messages. Now I will stringify the incoming check value with Devel::PartialDump so that you can see the actual structure that is tripping up validation. Also, I report the 'internal' validation error, so that if a particular element inside the Structured Type is failing validation, you will see that. There's a limit to how deep this internal reporting goes, but you shouldn't see any of the &quot;failed with ARRAY(XXXXXX)&quot; that we got with earlier versions of this module.</p>
<p>This support is continuing to expand, so it's best to use these messages for debugging purposes and not for creating messages that 'escape into the wild' such as error messages sent to the user.</p>
<p>Please see the test '12-error.t' for a more lengthy example. Your thoughts and preferable tests or code patches very welcome!</p> <h2>EXAMPLES</h2>
<p>Here are some additional example usage for structured types. All examples can be found also in the 't/examples.t' test. Your contributions are also welcomed.</p> <h3>Normalize a HashRef</h3>
<p>You need a hashref to conform to a canonical structure but are required accept a bunch of different incoming structures. You can normalize using the &quot;Dict&quot; type constraint and coercions. This example also shows structured types mixed which other MooseX::Types libraries.</p>

<pre>    package Test::MooseX::Meta::TypeConstraint::Structured::Examples::Normalize;
    use Moose;
    use DateTime;
    use MooseX::Types::Structured qw(Dict Tuple);
    use MooseX::Types::DateTime qw(DateTime);
    use MooseX::Types::Moose qw(Int Str Object);
    use MooseX::Types -declare =&gt; [qw(Name Age Person)];
    subtype Person,
     as Dict[
         name=&gt;Str,
         age=&gt;Int,
     ];
    coerce Person,
     from Dict[
         first=&gt;Str,
         last=&gt;Str,
         years=&gt;Int,
     ], via { +{
        name =&gt; &quot;$_-&gt;{first} $_-&gt;{last}&quot;,
        age =&gt; $_-&gt;{years},
     }},
     from Dict[
         fullname=&gt;Dict[
             last=&gt;Str,
             first=&gt;Str,
         ],
         dob=&gt;DateTime,
     ],
     ## DateTime needs to be inside of single quotes here to disambiguate the
     ## class package from the DataTime type constraint imported via the
     ## line &quot;use MooseX::Types::DateTime qw(DateTime);&quot;
     via { +{
        name =&gt; &quot;$_-&gt;{fullname}{first} $_-&gt;{fullname}{last}&quot;,
        age =&gt; ($_-&gt;{dob} - 'DateTime'-&gt;now)-&gt;years,
     }};
    has person =&gt; (is=&gt;'rw', isa=&gt;Person, coerce=&gt;1);
</pre>
<p>And now you can instantiate with all the following:</p>

<pre>    __PACKAGE__-&gt;new(
        person=&gt;{
            name=&gt;'John Napiorkowski',
            age=&gt;39,
        },
    );
    __PACKAGE__-&gt;new(
        person=&gt;{
            first=&gt;'John',
            last=&gt;'Napiorkowski',
            years=&gt;39,
        },
    );
    __PACKAGE__-&gt;new(
        person=&gt;{
            fullname =&gt; {
                first=&gt;'John',
                last=&gt;'Napiorkowski'
            },
            dob =&gt; 'DateTime'-&gt;new(
                year=&gt;1969,
                month=&gt;2,
                day=&gt;13
            ),
        },
    );
</pre>
<p>This technique is a way to support various ways to instantiate your class in a clean and declarative way.</p> <h2>SEE ALSO</h2>
<p>The following modules or resources may be of interest.</p>
<p>Moose, MooseX::Types, Moose::Meta::TypeConstraint, MooseX::Meta::TypeConstraint::Structured</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types-Structured&gt; (or bug-MooseX-Types-Structured@rt.cpan.org &lt;mailto:bug-MooseX-Types-Structured@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>John Napiorkowski &lt;jjnapiork@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Tomas (t0m) Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Robert Sedlacek &lt;rs@474.at&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Ansgar Burchardt &lt;ansgar@43-1.org&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>arcanez &lt;justin.d.hunter@gmail.com&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>D. Ilmari Mannsaaker &lt;ilmari@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by John Napiorkowski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
