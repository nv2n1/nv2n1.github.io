---
title: "Rose::DB::Tutorial(3)"
name: "rose-db-tutorial"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-tutorial/"
description: "Rose::DB::Tutorial – Best practices for using Rose::DB"
---

<p>Rose::DB::Tutorial – Best practices for using Rose::DB</p> <h2>INTRODUCTION</h2>
<p>This tutorial describes &quot;best practices&quot; for using Rose::DB in the most robust, maintainable manner. It does not replace the actual documentation, however. The actual Rose::DB documentation is still essential, and contains some good examples of its own.</p>
<p>In particular, you should read the description section of the Rose::DB documentation if you have not done so already. It describes the features and philosophy of Rose::DB. That information that will not be repeated here.</p> <h2>CONVENTIONS</h2>
<p>The examples in this tutorial will use the fictional &quot;My::&quot; namespace prefix. Your code should use whatever namespace you deem appropriate. Usually, it will be more akin to &quot;MyCorp::MyProject::&quot; (i.e., your corporation, organization, and/or project). I've chosen to use &quot;My::&quot; simply because it's shorter, and will help this tutorial stay within an 80-column width.</p>
<p>For the sake of brevity, the &quot;use strict&quot; directive and associated &quot;my&quot; declarations have been omitted from the example code. Needless to say, you should always &quot;use strict&quot; in your actual code.</p>
<p>Similarly, the traditional &quot;1;&quot; true value used at the end of each &quot;.pm&quot; file has been omitted from the examples. Don't forget to add this to the end of your actual Perl module files.</p> <h2>TUTORIAL</h2> <h3>Creating a subclass</h3>
<p>The first step when using Rose::DB in anything but a throw-away script is to create a trivial subclass. This is important because Rose::DB has a significant amount of class data. Using Rose::DB directly means that you will be reading and writing the same data as any other badly-behaved code that also uses Rose::DB directly.</p>
<p>In particular, the registry that contains all the information for each data source is class data, and is inherited from (that is, shared with) the base class by default. Creating a subclass allows you to have your own, private data source registry.</p>
<p>So, here's our initial Rose::DB subclass.</p>

<pre>  # File: My/DB.pm
  package My::DB;
  use Rose::DB;
  our @ISA = qw(Rose::DB);
  # Use a private registry for this class
  __PACKAGE__-&gt;use_private_registry;
</pre> <h3>Designing your namespace</h3>
<p>As described in the Rose::DB documentation, Rose::DB provides a two-level namespace for data sources, made up of a &quot;domain&quot; and a &quot;type.&quot; These are both arbitrary strings, so there's a lot of freedom to break up the namespace in any way you see fit. For example, sub-domains and sub-types can be created within each string using delimiter characters (e.g., &quot;::&quot; as in Perl's package namespace).</p>
<p>But let's back up. The simplest case is that you have just one data source, and therefore no need for a namespace at all. If this is the case, you can skip to the next section.</p>
<p>In the common case, it's usually sufficient to use simple words for both type and domain. As the name &quot;domain&quot; implies, this value usually represents the environment or surroundings. For example, a typical server application might use domains named &quot;development&quot;, &quot;qa&quot;, &quot;staging&quot;, and &quot;production&quot;.</p>
<p>The &quot;type&quot; portion of the namespace tends to be used to differentiate the applicability or contents of the data sources. Some example type names are &quot;main&quot; for the primary database, &quot;archive&quot; for a data warehouse database, and &quot;session&quot; for a database used to store transient session data.</p>
<p>The goal of namespace design is to allow data sources to be referred to symbolically, with names that make sense to you in your environment.</p> <h3>Registering data sources</h3>
<p>Now that you've decided on your namespace design (or lack thereof, if you have only one data source), it's time to register some data sources. To register a data source, call the register_db class method.</p>
<p>This can be done nearly anywhere, but it's most convenient to do it &quot;early&quot; and to link it somehow to your &quot;My::DB&quot; subclass. That is, when someone &quot;use&quot;s &quot;My::DB&quot;, they should not have to worry about whether or not all the data sources are registered.</p>
<p>In a server environment, there's usually some sort of start-up file that gets loaded before any &quot;end-user&quot; code (e.g., &quot;startup.pl&quot; by convention in a mod_perl Apache web server). That may be a good place to include your data source registration calls, but only if you're absolutely sure that &quot;My::DB&quot; will never be used outside the server environment.</p>
<p>A better, safer alternative is to put the data source registration calls directly in your Rose::DB subclass. This is the recommended approach. Here are some examples.</p>
<p><i>Just one data source</i></p>
<p>First, consider the case where a namespace is not necessary. You have a single data source and that's all. You don't care what it's named. Luckily, there are default values for both type and domain. Simply register your data source using these values and you're all set.</p>

<pre>    package My::DB;
    use Rose::DB;
    our @ISA = qw(Rose::DB);
    # Use a private registry for this class
    __PACKAGE__-&gt;use_private_registry;
    # Register your lone data source using the default type and domain
    __PACKAGE__-&gt;register_db(
      domain   =&gt; My::DB-&gt;default_domain,
      type     =&gt; My::DB-&gt;default_type,
      driver   =&gt; 'pg',
      database =&gt; 'my_db',
      host     =&gt; 'localhost',
      username =&gt; 'joeuser',
      password =&gt; 'mysecret',
    );
</pre>
<p>The domain and type parameters can actually be omitted entirely and they will still default to the values shown above. In other words, the following call to register_db is exactly equivalent to the one above.</p>

<pre>    # Register your lone data source using the default type and domain
    __PACKAGE__-&gt;register_db(
      driver   =&gt; 'pg',
      database =&gt; 'my_db',
      host     =&gt; 'localhost',
      username =&gt; 'joeuser',
      password =&gt; 'mysecret',
    );
</pre>
<p>To use &quot;My::DB&quot; in this kind of setup, simply omit the domain and type parameters from your calls to &quot;My::DB-&gt;new&quot;. They will automatically get the default values.</p>

<pre>    use My::DB;
    $db = My::DB-&gt;new(); # use default type and default domain
    print $db-&gt;username; # &quot;joeuser&quot;
    $dbh = $db-&gt;dbh;     # connect and get DBI database handle
</pre>
<p><i>Multiple data sources</i></p>
<p>Most commonly, you will have more than one data source. (And if you don't now, you probably will in the future. Better safe than sorry.) After you've designed your namespace, data source registration is straightforward. The only wrinkle is how to deal with the default domain and type.</p>
<p>I recommend setting the default domain and type to the &quot;safest&quot; values in your environment. For example, a domain of &quot;development&quot; and a type of &quot;main&quot; are reasonable choices. This allows you to use &quot;bare&quot; calls to &quot;My::DB-&gt;new()&quot; in your code (as shown in the simple, single data source example above).</p>
<p>Here's an example that includes two domains &quot;development&quot; and &quot;production&quot;, and two types, &quot;main&quot; and &quot;session.&quot; The default data source is the domain &quot;development&quot; and the type &quot;main&quot;.</p>

<pre>    package My::DB;
    use Rose::DB;
    our @ISA = qw(Rose::DB);
    # Use a private registry for this class
    __PACKAGE__-&gt;use_private_registry;
    # Set the default domain and type
    __PACKAGE__-&gt;default_domain('development');
    __PACKAGE__-&gt;default_type('main');
    # Register the data sources
    # Development:
    __PACKAGE__-&gt;register_db(
      domain   =&gt; 'development',
      type     =&gt; 'main',
      driver   =&gt; 'pg',
      database =&gt; 'dev_db',
      host     =&gt; 'localhost',
      username =&gt; 'devuser',
      password =&gt; 'mysecret',
    );
    __PACKAGE__-&gt;register_db(
      domain   =&gt; 'development',
      type     =&gt; 'session',
      driver   =&gt; 'mysql',
      database =&gt; 'session_db',
      host     =&gt; 'localhost',
      username =&gt; 'devmysql',
      password =&gt; 'mysqlpw',
    );
    # Production:
    __PACKAGE__-&gt;register_db(
      domain   =&gt; 'production',
      type     =&gt; 'main',
      driver   =&gt; 'pg',
      database =&gt; 'big_db',
      host     =&gt; 'dbserver.mycorp.com',
      username =&gt; 'dbadmin',
      password =&gt; 'prodsecret',
    );
    __PACKAGE__-&gt;register_db(
      domain   =&gt; 'production',
      type     =&gt; 'session',
      driver   =&gt; 'mysql',
      database =&gt; 'session_db',
      host     =&gt; 'sessions.mycorp.com',
      username =&gt; 'session_user',
      password =&gt; 'prodsesspw',
    );
</pre>
<p>Ideally, and as shown in the example above, all data source types are available in each domain. Combined with the consistent practice of never specifying an explicit domain when constructing your &quot;My::DB&quot; objects, this allows the domain to be switched as needed, without modifying any code in the actual application.</p>
<p>For example, imagine a mod_perl Apache web server environment running application code that constructs its &quot;My::DB&quot; objects like this:</p>

<pre>    $main_db    = My::DB-&gt;new('main');    
    $session_db = My::DB-&gt;new('session');
</pre>
<p>Now imagine a &quot;startup.pl&quot; file that contains the following:</p>

<pre>    # File: startup.pl
    use My::DB;
    if($ENV{'MYCORP_PRODUCTION_SERVER'})
    {
      My::DB-&gt;default_domain('production');
    }
    else
    {
      My::DB-&gt;default_domain('development');
    }
</pre>
<p>This deliberate use of defaults combined with a healthy dose of convention in your constructor calls can make it simple to move your code from one environment to another without any changes beyond the usual configuration management that must be done (e.g., for apache configuration files).</p>
<p>The determination of the current environment can be done in many different ways, of course. Checking an environment variable as shown above is probably not the best way to do it, but it makes for a simple example.</p>
<p>Another alternative is to use some sort of configuration/build management system to generate the Apache configuration files from templates. In that case, the templates could contain something like this:</p>

<pre>    [% IF in_production %]
        My::DB-&gt;default_domain('production');
    [% ELSE %]
        My::DB-&gt;default_domain('development');
    [% END %]
</pre>
<p>This would leave only the single, appropriate call in the completed &quot;startup.pl&quot; file.</p> <h3>Using your database objects</h3>
<p>Before trying to use Rose::DB objects, it's important to understand the primary goals of Rose::DB. The features are described in the Rose::DB documentation, but there is one thing that is left unsaid. Although Rose::DB is useful in isolation and provides many convenient methods and abstractions, its primary purpose is to encapsulate database-specific behaviors on behalf of Rose::DB::Object.</p>
<p>Of course, it could fill the same role for any Rose::DB::Object-like module, and for any code that does the same kinds of things. If you need to parse or format vendor-specific column values or want to use a simple form of reference counting to keep track of shared database handles, you may find Rose::DB useful.</p>
<p>The most common non-Rose::DB::Object-related use for Rose::DB is as a way to get a DBI database handle without sweating the details of how it's created or where it's connected. The previous sections of this tutorial cover everything you need to know to set up Rose::DB to be used in this capacity. Please be sure to read the Rose::DB documentation as well, particularly the database handle life-cycle management section.</p> <h2>DEVELOPMENT POLICY</h2>
<p>The Rose development policy applies to this, and all &quot;Rose::*&quot; modules. Please install Rose from CPAN and then run &quot;perldoc Rose&quot; for more information.</p> <h2>SUPPORT</h2>
<p>Any Rose::DB questions or problems can be posted to the Rose::DB::Object mailing list. (If the volume ever gets high enough, I'll create a separate list for Rose::DB. But it isn't an issue right now.) To subscribe to the list or view the archives, go here:</p>
<p>&lt;http://groups.google.com/group/rose-db-object&gt;</p>
<p>Although the mailing list is the preferred support mechanism, you can also email the author (see below) or file bugs using the CPAN bug tracking system:</p>
<p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Rose-DB&gt;</p>
<p>There's also a wiki and other resources linked from the Rose project home page:</p>
<p>&lt;http://rosecode.org&gt;</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
