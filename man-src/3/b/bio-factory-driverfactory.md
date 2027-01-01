---
title: "Bio::Factory::DriverFactory(3)"
name: "bio-factory-driverfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-factory-driverfactory/"
description: "Bio::Factory::DriverFactory – Base class for factory classes loading drivers"
---

<p>Bio::Factory::DriverFactory – Base class for factory classes loading drivers</p> <h2>SYNOPSIS</h2>
<pre><code> #this class is not instantiable</code></pre><h2>DESCRIPTION</h2>
<p>This a base class for factory classes that load drivers. Normally, you don't instantiate this class directly.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email Jason Stajich &lt;jason@bioperl.org&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>register_driver</h3>
<pre> Title   : register_driver
 Usage   : $factory-&gt;register_driver(&quot;genscan&quot;, &quot;Bio::Tools::Genscan&quot;);
 Function: Registers a driver a factory class should be able to instantiate.
           This method can be called both as an instance and as a class
           method.
 Returns : 
 Args    : Key of the driver (string) and the module implementing the driver
           (string).
</pre> <h3>driver_table</h3>
<pre> Title   : driver_table
 Usage   : $table = $factory-&gt;driver_table();
 Function: Returns a reference to the hash table storing associations of
           methods with drivers.
           You use this table to look up registered methods (keys) and
           drivers (values).
           In this implementation the table is class-specific and therefore
           shared by all instances. You can override this in a derived class,
           but note that this method can be called both as an instance and a
           class method.
           This will be the table used by the object internally. You should
           definitely know what you're doing if you modify the table's
           contents. Modifications are shared by _all_ instances, those present
           and those yet to be created.
 Returns : A reference to a hash table.
 Args    :
</pre> <h3>get_driver</h3>
<pre> Title   : get_driver
 Usage   : $module = $factory-&gt;get_driver(&quot;genscan&quot;);
 Function: Returns the module implementing a driver registered under the
           given key.
 Example : 
 Returns : A string.
 Args    : Key of the driver (string).
</pre> <h3>_load_module</h3>
<pre> Title   : _load_module
 Usage   : $self-&gt;_load_module(&quot;Bio::Tools::Genscan&quot;);
 Function: Loads up (like use) a module at run time on demand.
 Example : 
 Returns : TRUE on success
 Args    :
</pre>
