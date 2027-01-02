---
title: "UR::Observer(3)"
name: "ur-observer"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-observer/"
description: "UR::Observer – bind callbacks to object changes"
---

<p>UR::Observer – bind callbacks to object changes</p> <h2>SYNOPSIS</h2>
<pre><code>    $rocket = Acme::Rocket-&gt;create(
        fuel_level =&gt; 100
    );
    
    $observer = $rocket-&gt;add_observer(
        aspect =&gt; 'fuel_level',
        callback =&gt; 
            sub {
                print "fuel level is: " . shift-&gt;fuel_level . "\n"
            },
        priority =&gt; 2,
    );
    $observer2 = UR::Observer-&gt;create(
        subject_class_name =&gt; 'Acme::Rocket',
        subject_id    =&gt; $rocket-&gt;id,
        aspect =&gt; 'fuel_level',
        callback =&gt;
            sub {
                my($self,$changed_aspect,$old_value,$new_value) = @_;
                if ($new_value == 0) {
                    print "Bail out!\n";
                }
            },
        priority =&gt; 0
    );
    for (3 .. 0) {
        $rocket-&gt;fuel_level($_);
    }
    # fuel level is: 3
    # fuel level is: 2
    # fuel level is: 1
    # Bail out!
    # fuel level is: 0
    
    $observer-&gt;delete;</code></pre><h2>DESCRIPTION</h2>
<p>UR::Observer implements the observer pattern for UR objects. These observers can be attached to individual object instances, or to whole classes. They can send notifications for changes to object attributes, or to other state changes such as when an object is loaded from its datasource or deleted.</p> <h2>CONSTRUCTOR</h2>
<p>Observers can be created either by using the method add_observer() on another class, or by calling create() on the UR::Observer class.</p>

<pre>  my $o1 = Some::Other::Class-&gt;add_observer(...);
  my $o2 = $object_instance-&gt;add_observer(...);
  my $o3 = UR::Observer-&gt;create(...);
</pre>
<p>The constructor accepts these parameters:</p>
<dl> 
<dt>subject_class_name</dt> 
<dd>The name of the class the observer is watching. If this observer is being created via add_observer(), then it figures out the subject_class_name from the class or object it is being called on.</dd> 
<dt>subject_id</dt> 
<dd>The ID of the object the observer is watching. If this observer is being created via add_observer(), then it figures out the subject_id from the object it was called on. If add_observer() was called as a class method, then subject_id is omitted, and means that the observer should fire for changes on any instance of the class or sub-class.</dd> 
<dt>priority</dt> 
<dd>A numeric value used to determine the order the callbacks are fired. Lower numbers are higher priority, and are run before callbacks with a numerically higher priority. The default priority is 1. Negative numbers are ok.</dd> 
<dt>aspect</dt> 
<dd>The attribute the observer is watching for changes on. The aspect is commonly one of the properties of the class. In this case, the callback is fired after the property's value changes. aspect can be omitted, which means the observer should fire for any change in the object state. If both subject_id and aspect are omitted, then the observer will fire for any change to any instance of the class. <p>There are other, system-level aspects that can be watched for that correspond to other types of state change:</p> </dd>
</dl> <dl> 
<dt>create</dt> 
<dd>After a new object instance is created</dd> 
<dt>delete</dt> 
<dd>After an n object instance is deleted</dd> 
<dt>load</dt> 
<dd>After an object instance is loaded from its data source</dd> 
<dt>commit</dt> 
<dd>After an object instance has changes saved to its data source</dd>
</dl> 
<dl> 
<dt>callback</dt> 
<dd>A coderef that is called after the observer's event happens. The coderef is passed four parameters: $self, $aspect, $old_value, $new_value. In this case, $self is the object that is changing, not the UR::Observer instance (unless, of course, you have created an observer on UR::Observer). The return value of the callback is ignored.</dd> 
<dt>once</dt> 
<dd>If the 'once' attribute is true, the observer is deleted immediately after the callback is run. This has the effect of running the callback only once, no matter how many times the observer condition is triggered.</dd> 
<dt>note</dt> 
<dd>A text string that is ignored by the system</dd>
</dl> <h3>Custom aspects</h3>
<p>You can create an observer for an aspect that is neither a property nor one of the system aspects by listing the aspect names in the metadata for the class.</p>

<pre>    class My::Class {
        has =&gt; [ 'prop_a', 'another_prop' ],
        valid_signals =&gt; ['custom', 'pow' ],
    };
    my $o = My::Class-&gt;add_observer(
                aspect =&gt; 'pow',
                callback =&gt; sub { print &quot;POW!\n&quot; },
            );
    My::Class-&gt;__signal_observers__('pow');  # POW!
    my $obj = My::Class-&gt;create(prop_a =&gt; 1);
    $obj-&gt;__signal_observers__('custom');  # not an error
</pre>
<p>To help catch typos, creating an observer for a non-standard aspect throws an exception unless the named aspect is in the list of 'valid_signals' in the class metadata. Nothing in the system will trigger these observers, but they can be triggered in your own code using the &quot;__signal_observers()__&quot; class or object method. Sending a signal for an aspect that no observers are watching for is not an error.</p>
