---
title: "Tk::Derived(3)"
name: "tk-derived"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-derived/"
description: "Tk::Derived – Base class for widgets derived from others"
---

<p>Tk::Derived – Base class for widgets derived from others</p> <h2>SYNOPSIS</h2>
<pre><code>    package Tk::MyNewWidget;
    use Tk::widgets qw/ BaseWidget, list of Tk widgets /;
    use base qw/ Tk::Derived Tk::BaseWidget /;
    Construct Tk::Widget 'MyNewWidget';
    sub ClassInit {
        my( $class, $mw ) = @_;
        #... e.g., class bindings here ...
        $class-&gt;SUPER::ClassInit( $mw );
    }
    sub Populate {
        my( $self, $args ) = @_;
        my $flag = delete $args-&gt;{-flag};
        if( defined $flag ) {
            # handle -flag =&gt; xxx which can only be done at create
            # time the delete above ensures that new() does not try
            # and do  $self-&gt;configure( -flag =&gt; xxx );
        }
        $self-&gt;SUPER::Populate( $args );
        $self = $self-&gt;Component( ... );
        $self-&gt;Delegates( ... );
        $self-&gt;ConfigSpecs(
            '-cursor'    =&gt; [ SELF, 'cursor', 'Cursor',   undef ],
            '-something' =&gt; [ METHOD, dbName,  dbClass, default ],
            '-text'      =&gt; [ $label, dbName,  dbClass, default ],
            '-heading'   =&gt; [ {-text =&gt; $head},
                                heading, Heading,  'My Heading' ],
       ); 
   }
   sub something {
       my( $self, $value) = @_;
       if ( @_ &gt; 1 ) {
          # set it
       }
       return # current value
   }</code></pre><h2>DESCRIPTION</h2>
<p>Tk::Derived is used with Perl's multiple inheritance to override some methods normally inherited from Tk::Widget.</p>
<p>Tk::Derived should precede any Tk widgets in the class's base class definition.</p>
<p>Tk::Derived's main purpose is to apply wrappers to &quot;configure&quot; and &quot;cget&quot; methods of widgets to allow the derived widget to add to or modify behaviour of the configure options supported by the base widget.</p>
<p>The derived class should normally override the &quot;Populate&quot; method provided by Tk::Derived and call &quot;ConfigSpecs&quot; to declare configure options.</p>
<p>The public methods provided by Tk::Derived are as follows:</p>
<dl> 
<dt>-&gt;ConfigSpecs(-<i>key</i> =&gt; [<i>kind</i>, <i>name</i>, <i>Class</i>, <i>default</i>], ...)</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Tk::ConfigSpecs Tk::mega Tk::composite</p>
