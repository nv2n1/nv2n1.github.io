---
title: "switched(3)"
name: "switched"
section: "3"
letter: "s"
url: "/docs/linux/man/3-switched/"
description: "switched – switch/option management."
---

<p>switched – switch/option management.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require switched ?2.2.2?</p><p>&lt;switched&gt; complete this</p><p>&lt;switched&gt; options this</p><p>&lt;switched&gt; set-option this value</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>switched</b> class serves as base class for user classes with switch / option configuration procedures. It provides facilities for managing options through a simple interface.</p>
<p>For example:</p> <pre>set vehicle [new car -length 4.5 -width 2 -power 100 -fuel diesel]
puts &quot;my car was running on [switched::cget $vehicle -fuel]&quot;
switched::configure $vehicle -power 40 -fuel electricity
puts &quot;but is now running on clean [switched::cget $vehicle -fuel]&quot;
</pre> <p>Of course, as you might have guessed, the <b>car</b> class is derived from the <b>switched</b> class. Let us see how it works:</p> <pre>class car {
    proc car {this args} switched {$args} {
        # car specific initialization code here
        switched::complete $this
    }
    ...
}
</pre> <p>The switched class constructor takes the optional configuration option / value pairs as parameters. The switched class layer then completely manages the switched options: it checks their validity, stores their values and provides a clean interface to the user layer configuration setting procedures.</p>
<p>The switched class members available to the programmer are:</p>
<dl> 
<dt><b>&lt;switched&gt;</b> <b>complete</b> <i>this</i></dt> 
<dd>This procedure is used to tell the switched layer that the derived class object (a car in the examples) is completely built. At that time, the initial configuration of the switched object occurs, using default option values (see procedure <b>options</b>) eventually overridden by construction time values, passed at the time of the <b>new</b> operator invocation. This procedure must be called only once, usually around or at the end of the derived class constructor. (<i>Note</i>: Also check the <b>complete</b> data member later in this chapter).</dd> 
<dt><b>&lt;switched&gt;</b> <b>options</b> <i>this</i></dt> 
<dd>This procedure must return the configuration description for <i>all</i> options that the switched object will accept. It is a pure virtual member procedure and therefore its implementation is <i>mandatory</i> in the derived class layer. The procedure must return a list of lists. Each list pertains to a single option and is composed of the switch name, the default value for the option and an optional initial value. For example:  </dd>
</dl> <pre>class car {
    ...
    proc options {this} {
        return [list [list -fuel petrol petrol] [list -length {} {}] [list -power {} {}] [list -width {} {}] ]
    }
    proc set-fuel {this value} {
        ...
    }
    ...
}
</pre> <p>In this case, 4 options are specified: <b>fuel</b>, <b>length</b>, <b>power</b> and <b>width</b>. The default and initial values for the <b>fuel</b> option are identical and set to <b>petrol</b>. For the other options, values are all empty.</p>
<p>For each option, there must be a corresponding <b>set-</b><b>option</b> procedure defined in the derived class layer. For example, since we defined a <b>fuel</b> option, there is a <b>set-fuel</b> procedure in the car class. The parameters always are the object identifier (since this is not a static procedure, but rather a dynamically defined virtual one), followed by the new value for the option. A <b>set-</b><b>option</b> procedure is only invoked if the new value differs from the current one (a caching scheme for improving performance), or if there is no initial value set in the <b>options</b> procedure for that option.</p>
<p>In this procedure, if the initial value differs from the default value or is omitted, then initial configuration is forced and the corresponding <b>set-</b><b>option</b> procedure is invoked by the switched <b>complete</b> procedure located at the end of the derived class constructor. For example:</p> <pre>class car {
    ...
    proc options {this} {
        return [list [list -fuel petrol] [list -length {} {}] [list -power 100 50] [list -width {} {}] ]
    }
    ...
}
</pre> <dl> 
 
<dd>In this case, configuration is forced on the <b>fuel</b> and <b>power</b> options, that is the corresponding <b>set-</b><b>option</b> procedures will be invoked when the switched object is constructed (see <b>set-</b><b>option</b> procedures documentation below). <p>For the <b>fuel</b> option, since there is no initial value, the <b>set-</b><b>fuel</b> procedure is called with the default value (<b>petrol</b>) as argument. For the <b>power</b> option, since the initial value differs from the default value, the <b>set-</b><b>power</b> procedure is called with the initial value as argument (<b>50</b>).</p> <p>For the other options, since the initial values (last elements of the option lists) are identical to their default values, the corresponding <b>set-</b><b>option</b> procedures will not be invoked. It is the programmer's responsibility to insure that the initial option values are correct.</p> </dd>
</dl>
<dl> 
<dt><b>&lt;switched&gt;</b> <b>set-</b><b>option</b> <i>this</i> <i>value</i></dt> 
<dd>These procedures may be viewed as dynamic virtual functions. There must be one implementation per supported option, as returned by the <b>options</b> procedure. For example:</dd>
</dl> <pre>class car {
    ...
    proc options {this} {
        return [list ...
            [list -width {} {}] ]
    }
    ...
    proc set-width {this value} {
        ...
    }
    ...
}
</pre> <dl> 
 
<dd>Since the <b>-width</b> option was listed in the <b>options</b> procedure, a <b>set-width</b> procedure implementation is provided, which of course would proceed to set the width of the car (and would modify the looks of a graphical representation, for example). <p>As you add a supported <b>option</b> in the list returned by the <b>options</b> procedure, the corresponding <b>set-</b><b>option</b> procedure may be called as soon as the switched object is complete, which occurs when the switched level <b>complete</b> procedure is invoked. For example:</p>  </dd>
</dl> <pre>class car {
    proc car {this args} switched {args} {
        ...
        switched::complete $this
   }
    ...
    proc options {this} {
        return [list [list -fuel petrol] [list -length 4.5] [list -power 350] [list -width 1.8] ]
    }
    proc set-fuel {this value} {
        ...
    }
    proc set-length {this value} {
        ...
    }
    proc set-power {this value} {
        ...
    }
    proc set-width {this value} {
        ...
    }
}
new car
</pre> <p>In this case, a new car is created with no options, which causes the car constructor to be called, which in turns calls the switched level <b>complete</b> procedure after the car object layer is completely initialized. At this point, since there are no initial values in any option list in the options procedure, the <b>set-fuel</b> procedure is called with its default value of <b>petrol</b> as parameter, followed by the <b>set-length</b> call with <b>4.5</b> value, <b>set-power</b> with <b>350</b> value and finally with <b>set-width</b> with <b>1.8</b> as parameter. This is a good way to test the <b>set-</b><b>option</b> procedures when debugging, and when done, just fill-in the initial option values.</p>
<p>The switched layer checks that an option is valid (that is, listed in the <b>options</b> procedure) but obviously does not check the validity of the value passed to the <b>set-</b><b>option</b> procedure, which should throw an error (for example by using the Tcl error command) if the value is invalid.</p>
<p>The switched layer also keeps track of the options current values, so that a <b>set-</b><b>option</b> procedure is called only when the corresponding option value passed as parameter is different from the current value (see <b>-option</b> data members description).</p>
<dl> 
<dt><b>-option</b></dt> 
<dd> <p>The <b>-option</b> data member is an options current value. There is one for each option listed in the options procedure. It is a read-only value which the switched layer checks against when an option is changed. It is rarely used at the layer derived from switched, except in the few cases, such as in the following example:</p>  </dd>
</dl> <pre>...
proc car::options {this} {
    return {
        ...
        {-manufacturer {} {}}
        ...
    }
}
proc car::set-manufacturer {this value} {}
proc car::printData {this} {
    puts &quot;manufacturer: $switched::($this,-manufacturer)&quot;
    ...
}
</pre> <p>In this case, the manufacturer's name is stored at the switched layer level (this is why the set-manufacturer procedure has nothing to do) and later retrieved in the printData procedure.</p>
<dl> 
<dt><b>complete</b></dt> 
<dd> <p>The <b>complete</b> data member (not to be confused with the <b>complete</b> procedure) is a boolean. Its initial value is <b>false</b> and it is set to <b>true</b> at the very end of the switched <b>complete</b> procedure. It becomes useful when some options should be set at construction time only and not dynamically, as the following example shows:</p>  </dd>
</dl> <pre>proc car::set-width {this value} {
    if {$switched::($this,complete)} {
        error {option -width cannot be set dynamically}
    }
    ...
}
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>stooop</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>C++, class, object, object oriented</p> <h2>CATEGORY</h2>
<p>Programming tools</p>
