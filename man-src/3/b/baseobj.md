---

title: "baseobj(3)"
name: "baseobj"
section: "3"
letter: "b"
url: "/docs/linux/man/3-baseobj/"
description: "baseobj – Base object"
---

<p>baseobj – Base object</p> <h2>DESCRIPTION</h2>
<p>Base class so objects will inherit the methods providing the string representation of the object and methods to change the verbosity of such string representation. It also includes a simple debug printing and logging mechanism including methods to change the debug verbosity level and methods to add debug levels.</p> <h2>CLASSES</h2> <h3>class BaseObj(builtins.object)</h3>
<pre>BaseObj(*kwts, **kwds)
Base class so objects will inherit the methods providing the string
representation of the object and a simple debug printing and logging
mechanism.
Usage:
    from baseobj import BaseObj
    # Named arguments
    x = BaseObj(a=1, b=2)
    # Dictionary argument
    x = BaseObj({'a':1, 'b':2})
    # Tuple arguments: first for keys and second for the values
    x = BaseObj(['a', 'b'], [1, 2])
    # All of the above will create an object having two attributes:
    x.a = 1 and x.b = 2
    # Add attribute name, this will be the only attribute to be displayed
    x.set_attrlist(&quot;a&quot;)
    # Add list of attribute names to be displayed in that order
    x.set_attrlist([&quot;a&quot;, &quot;b&quot;])
    # Set attribute with ordered display rights
    x.set_attr(&quot;a&quot;, 1)
    # This is the same as
    setattr(x, &quot;a&quot;, 1) or x.a = 1
    x.set_attrlist(&quot;a&quot;)
    # Set attribute with switch duplicate
    # The following creates an extra attribute &quot;switch&quot; with
    # the same value as attribute &quot;a&quot;:
    #   x.a == x.switch
    #   x.a is x.switch
    x.set_attr(&quot;a&quot;, 1, switch=True)
    # Make the current object flat by allowing all the attributes
    # for the new attribute to be accessed directly by the current
    # object so the following is True:
    #   x.d == x.c.d
    x.set_attr(&quot;c&quot;, BaseObj(d=11, e=22), switch=True)
    # Set the comparison attribute so x == x.a is True
    x.set_eqattr(&quot;a&quot;)
    # Set verbose level of object's string representation
    x.debug_repr(level)
    # Set string format for verbose level 1
    x.set_strfmt(1, &quot;arg1:{0}&quot;)
    # In the above example the first positional argument is &quot;a&quot;
    # so the str(x) gives &quot;arg1:1&quot;
    # Set attribute shared by all instances
    # If a global or shared attribute is set on one instance,
    # all other instances will have access to it:
    #   y = BaseObj(d=2, e=3)
    # then the following is true
    #   x.g == y.g
    #   x.g is y.g
    x.set_global(&quot;g&quot;, 5)
    # Set level mask to display all debug messages matching mask
    x.debug_level(0xFF)
    # Add a debug mapping for mask 0x100
    x.debug_map(0x100, 'opts', &quot;OPTS: &quot;)
    # Set global indentation to 4 spaces for dprint
    x.dindent(4)
    # Set global indentation to 4 spaces for displaying objects
    x.sindent(4)
    # Set global truncation to 64 for displaying string objects
    x.strsize(64)
    # Do not display timestamp for dprint messages
    x.tstamp(enable=False)
    # Change timestamp format to include the date
    x.tstamp(fmt=&quot;{0:date:%Y-%m-%d %H:%M:%S.%q} &quot;)
    # Get timestamp if enabled, else return an empty string
    out = x.timestamp()
    # Open log file
    x.open_log(logfile)
    # Close log file
    x.close_log()
    # Write data to log file
    x.write_log(data)
    # Format the given arguments
    out = x.format(&quot;{0:x} - {1}&quot;, 1, &quot;hello&quot;)
    # Format the object attributes set by set_attrlist()
    out = x.format(&quot;{0:x} - {1}&quot;)
    # Print debug message only if OPTS bitmap matches the current
    # debug level mask
    x.dprint(&quot;OPTS&quot;, &quot;This is an OPTS debug message&quot;)
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__eq__(self, other)</b>
Comparison method: this object is treated like the attribute
defined by set_eqattr()</pre>
<pre><b>__getattr__(self, attr)</b>
Return the attribute value for which the lookup has not found
the attribute in the usual places. It checks the internal
dictionary for any attribute references, it checks if this
is a flat object and returns the appropriate attribute.
And finally, if any of the attributes listed in _attrlist
does not exist it returns None as if they exist but not
defined</pre>
<pre><b>__init__(self, *kwts, **kwds)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre>
<pre><b>__ne__(self, other)</b>
Comparison method: this object is treated like the attribute
defined by set_eqattr()</pre>
<pre><b>__repr__(self)</b>
String representation of object
The representation depends on the verbose level set by debug_repr().
If set to 0 the generic object representation is returned, else
the representation of the object includes all object attributes
and their values with proper indentation.</pre>
<pre><b>__str__(self)</b>
Informal string representation of object
The representation depends on the verbose level set by debug_repr().
If set to 0 the generic object representation is returned, else
the representation of the object includes all object attributes
and their values.</pre>
<pre><b>close_log(self)</b>
Close log file.</pre>
<pre><b>debug_level(self, level=0)</b>
Set debug level mask.
</pre> <dl> 
<dt><b>level:</b></dt> 
<dd> <pre>Level to set. This could be a number or a string expression
of names defined by debug_map()</pre> </dd>
</dl> <pre>Examples:
    # Set level
    x.debug_level(0xFF)
    # Set level using expression
    x.debug_level('all')
    x.debug_level('debug ^ 1')</pre> <pre><b>dprint(self, level, msg, indent=0)</b>
Print debug message if level is allowed by the verbose level
given in debug_level().</pre>
<pre><b>format(self, fmt, *kwts, **kwds)</b>
Format the arguments and return the string using the format given.
If no arguments are given either positional or named then object
attributes set by set_attrlist() are used as positional arguments
and all object attributes are used as named arguments
</pre> <dl> 
<dt><b>fmt:</b></dt> 
<dd> <pre>String format to use for the arguments, where {0}, {1}, etc.
are used for positional arguments and {name1}, {name2}, etc.
are used for named arguments given after fmt.</pre> </dd>
</dl> <pre><b>open_log(self, logfile)</b>
Open log file.</pre>
<pre><b>set_attr(self, name, value, switch=False)</b>
Add name/value as an object attribute and add the name to the
list of attributes to display
</pre> <dl> 
<dt><b>name:</b></dt> 
<dd> <pre>Attribute name</pre> </dd> 
<dt><b>value:</b></dt> 
<dd> <pre>Attribute value</pre> </dd>
</dl> <pre><b>set_attrlist(self, attr)</b>
Add list of attribute names in object to display by str() or repr()
</pre> <dl> 
<dt><b>attr:</b></dt> 
<dd> <pre>Name or list of names to add to the list of attribute names
to display</pre> </dd>
</dl> <pre><b>set_eqattr(self, attr)</b>
Set the comparison attribute
</pre> <dl> 
<dt><b>attr:</b></dt> 
<dd> <pre>Attribute to use for object comparison</pre> </dd>
</dl> <pre>Examples:
    x = BaseObj(a=1, b=2)
    x.set_eqattr(&quot;a&quot;)
    x == 1 will return True, the same as x.a == 1</pre> <pre><b>set_global(self, name, value)</b>
Set global variable.</pre>
<pre><b>set_strfmt(self, level, format)</b>
Save format for given display level
</pre> <dl> 
<dt><b>level:</b></dt> 
<dd> <pre>Display level given as a first argument</pre> </dd> 
<dt><b>format:</b></dt> 
<dd> <pre>String format for given display level, given as a second argument</pre> </dd>
</dl> <pre><b>Static methods defined here:</b>
----------------------------</pre>
<pre><b>debug_map(bitmap, name='', disp='')</b>
Add a debug mapping.
Generic debug levels map
  &lt;bitmap&gt;  &lt;name&gt;  &lt;disp prefix&gt;
   0x000    'none'
   0x001    'info'  'INFO: ' # Display info messages only
   0x0FF    'debug' 'DBG:  ' # Display info and all debug messages (0x02-0x80)
  &gt;0x100    user defined verbose levels</pre>
<pre><b>debug_repr(level=None)</b>
Return or set verbose level of object's string representation.
When setting the verbose level, return the verbose level before
setting it.
</pre> <dl> 
<dt><b>level:</b></dt> 
<dd> <pre>Level of verbosity to set</pre> </dd>
</dl> <pre>Examples:
    # Set verbose level to its minimal object representation
    x.debug_repr(0)
    # Object representation is a bit more verbose
    x.debug_repr(1)
    # Object representation is a lot more verbose
    x.debug_repr(2)</pre> <pre><b>dindent(indent=None)</b>
Set global dprint indentation.</pre>
<pre><b>dprint_count()</b>
Return the number of dprint messages actually displayed.</pre>
<pre><b>flush_log()</b>
Flush data to log file.</pre>
<pre><b>sindent(indent=None)</b>
Set global object indentation.</pre>
<pre><b>strsize(size)</b>
Set global string truncation.</pre>
<pre><b>timestamp(fmt=None)</b>
Return the timestamp if it is enabled.
</pre> <dl> 
<dt><b>fmt:</b></dt> 
<dd> <pre>Timestamp format, default is given by the format
set by tstamp()</pre> </dd>
</dl> <pre><b>tstamp(enable=None, fmt=None)</b>
Enable/disable timestamps on dprint messages and/or
set the default format for timestamps
</pre> <dl> 
<dt><b>enable:</b></dt> 
<dd> <pre>Boolean to enable/disable timestamps</pre> </dd> 
<dt><b>fmt:</b></dt> 
<dd> <pre>Set timestamp format</pre> </dd>
</dl> <pre><b>write_log(data)</b>
Write data to log file.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-formatstr/">formatstr</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
