---
title: "Config::Merge(3)"
name: "config-merge"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-merge/"
description: "Config::Merge – load a configuration directory tree containing YAML, JSON, XML, Perl, INI or Config::General files"
---

<p>Config::Merge – load a configuration directory tree containing YAML, JSON, XML, Perl, INI or Config::General files</p> <h2>SYNOPSIS</h2>
<pre><code>   OO style
   -------------------------------------------------------
   use Config::Merge();
   my $config    = Config::Merge-&gt;new('/path/to/config');
   @hosts        = $config-&gt;('db.hosts.session');
   $hosts_ref    = $config-&gt;('db.hosts.session');
   @cloned_hosts = $config-&gt;clone('db.hosts.session');
   -------------------------------------------------------</code></pre><p>OR</p><pre><code>   Functional style
   -------------------------------------------------------
   # On startup
   use Config::Merge('My::Config' =&gt; '/path/to/config');
   # Then, in any module where you want to use the config
   package My::Module;
   use My::Config;
   @hosts        = C('db.hosts.sesssion');
   $hosts_ref    = C('db.hosts.sesssion');
   @cloned_hosts = My::Config::clone('db.hosts.session');
   $config       = My::Config::object;
   -------------------------------------------------------</code></pre><p>ADVANCED USAGE</p><pre><code>   OO style
   -------------------------------------------------------
   my $config    = Config::Merge-&gt;new(
       path      =&gt; '/path/to/config',
       skip      =&gt; sub {} | regex | {} ,
       is_local  =&gt; sub {} | regex | {} ,
       load_as   =&gt; sub {} | regex ,
       sort      =&gt; sub {} ,
       debug     =&gt; 1 | 0
   );
   -------------------------------------------------------
   Functional style
   -------------------------------------------------------
   use Config::Merge(
       'My::Config' =&gt; '/path/to/config',
       {
           skip      =&gt; sub {} | regex | {} ,
           is_local  =&gt; sub {} | regex | {} ,
           load_as   =&gt; sub {} | regex ,
           sort      =&gt; sub {} ,
           debug     =&gt; 1 | 0
       }
   );
   # Also, you can subclass these:
     package My::Config;
     sub skip {
         ...
     }
   -------------------------------------------------------</code></pre><h2>DESCRIPTION</h2>
<p>Config::Merge is a configuration module which has six goals:</p>
<ul> <li>Flexible storage <p>Store all configuration in your format(s) of choice (YAML, JSON, INI, XML, Perl, Config::General / Apache-style config) broken down into individual files in a configuration directory tree, for easy maintenance. <br/> See &quot;CONFIG TREE LAYOUT&quot;</p> </li> <li>Flexible access <p>Provide a simple, easy to read, concise way of accessing the configuration values (similar to Template). See &quot;ACCESSING CONFIG DATA&quot;</p> </li> <li>Minimal maintenance <p>Specify the location of the configuration files only once per application, so that it requires minimal effort to relocate. See &quot;USING Config::Merge&quot;</p> </li> <li>Easy to alter development environment <p>Provide a way for overriding configuration values on a development machine, so that differences between the dev environment and the live environment do not get copied over accidentally. See &quot;OVERRIDING CONFIG LOCALLY&quot;</p> </li> <li>Minimise memory use <p>Load all config at startup so that (eg in the mod_perl environment) the data is shared between all child processes. See &quot;MINIMISING MEMORY USE&quot;</p> </li> <li>Flexible implementation <p>You may want to use a different schema for your configuration files, so you can pass in (or subclass) methods for determining how your files are merged. See &quot;ADVANCED USAGE&quot;.</p> </li>
</ul> <h2>USING &quot;Config::Merge&quot;</h2>
<p>There are two ways to use &quot;Config::Merge&quot;:</p>
<dl> 
<dt>OO STYLE</dt> 
<dd> <pre>   use Config::Merge();
   my $config    = Config::Merge-&gt;new('/path/to/config');
   @hosts        = $config-&gt;('db.hosts.session');
   $hosts_ref    = $config-&gt;('db.hosts.session');
   @cloned_hosts = $config-&gt;clone('db.hosts.session');
    </pre> <p>Also, see &quot;ADVANCED USAGE&quot;.</p> </dd> 
<dt>YOUR OWN CONFIG CLASS (functional style)</dt> 
<dd>The following code:  <pre>   # On startup
   use Config::Merge('My::Config' =&gt; '/path/to/config');
    </pre> </dd>
</dl> <ul> <li>auto-generates the class &quot;My::Config&quot;</li> <li>loads the configuration data in '/path/to/config'</li> <li>creates the subs &quot;My::Config::C&quot;, &quot;My::Config::clone&quot; and &quot;My::Config::object&quot;.</li>
</ul> <p>Then when you want your application to have access to your configuration data, you add this (eg in your class &quot;My::Module&quot;):</p>

<pre>   package My::Module;
   use My::Config;       # Note, no ()
</pre>
<p>This exports the sub &quot;C&quot; into your current package, which allows you to access your configuation data as follows:</p>

<pre>   @hosts        = C('db.hosts.sesssion');
   $hosts_ref    = C('db.hosts.sesssion');
   @cloned_hosts = My::Config::clone('db.hosts.session');
   $config       = My::Config::object;
</pre> <h2>CONFIG TREE LAYOUT</h2>
<p>Config::Merge reads the data from any number (and type) of config files stored in a directory tree. File names and directory names are used as keys in the configuration hash.</p>
<p>It uses file extensions to decide what type of data the file contains, so:</p>

<pre>    YAML            : .yaml .yml
    JSON            : .json .jsn
    XML             : .xml
    INI             : .ini
    Perl            : .perl .pl
    Config::General : .conf .cnf
</pre>
<p>When loading your config data, Config::Merge starts at the directory specified at startup (see &quot;USING Config::Merge&quot;) and looks through all the sub-directories for files ending in one of the above extensions.</p>
<p>The name of the file or subdirectory is used as the first key. So:</p>

<pre>    global/
        db.yaml:
            username : admin
            hosts:
                     - host1
                     - host2
            password:
              host1:   password1
              host2:   password2
</pre>
<p>would be loaded as :</p>

<pre>    $Config = {
       global =&gt; {
           db =&gt; {
               username =&gt; 'admin',
               password =&gt; { host1 =&gt; 'password1', host2 =&gt; 'password2'},
               hosts    =&gt; ['host1','host2'],
           }
       }
    }
</pre>
<p>Subdirectories are processed before the current directory, so you can have a directory and a config file with the same name, and the values will be merged into a single hash, so for instance, you can have:</p>

<pre>    confdir:
       syndication/
       --data_types/
         --traffic.yaml
         --headlines.yaml
       --data_types.ini
       syndication.conf
</pre>
<p>The config items in syndication.conf will be added to (or overwrite) the items loaded into the syndication namespace via the subdirectory called syndication.</p> <h2>OVERRIDING CONFIG LOCALLY</h2>
<p>The situation often arises where it is necessary to specify different config values on different machines. For instance, the database host on a dev machine may be different from the host on the live application. Also, see &quot;ADVANCED USAGE&quot; which provides you with other means to merge local data.</p>
<p>Instead of changing this data during dev and then having to remember to change it back before putting the new code live, we have a mechanism for overriding config locally in a &quot;local.*&quot; file and then, as long as that file never gets uploaded to live, you are protected.</p>
<p>You can put a file called &quot;local.*&quot; (where * is any of the recognised extensions) in any sub-directory, and the data in this file will be merged with the existing data.</p>
<p>Just make sure that the &quot;local.*&quot; files are never checked into your live code.</p>
<p>For instance, if we have:</p>

<pre>    confdir:
        db.yaml
        local.yaml
</pre>
<p>and db.yaml has :</p>

<pre>    connections:
        default_settings:
            host:       localhost
            table:      abc
            password:   123
</pre>
<p>And in local.yaml:</p>

<pre>    db:
        connections:
            default_settings:
                password:   456
</pre>
<p>the resulting configuration will look like this:</p>

<pre>    db:
        connections:
            default_settings:
                host:       localhost
                table:      abc
                password:   456
</pre> <h2>ACCESSING CONFIG DATA</h2>
<p>All configuration data is loaded into a single hash, eg:</p>

<pre>    $config = {
        db    =&gt; {
            hosts  =&gt; {
                session  =&gt; ['host1','host2','host3'],
                images   =&gt; ['host1','host2','host3'],
                etc...
            }
        }
    }
</pre>
<p>If you want to access it via standard Perl dereferences, you can just ask for the hash:</p>

<pre>    OO:
       $data_ref  = $config-&gt;();
       $hosts_ref = $data_ref-&gt;{db}{hosts}{session};
       $host_1    = $data_ref-&gt;{db}{hosts}{session}[0];
    Functional:
       $data_ref  = C();
       $hosts_ref = $data_ref-&gt;{db}{hosts}{session};
       $host_1    = $data_ref-&gt;{db}{hosts}{session}[0];
</pre>
<p>However, &quot;Config::Merge&quot; also provides an easy to read dot-notation in the style of Template Toolkit: &quot;('key1.key2.keyn')&quot;.</p>
<p>A key can be the key of a hash or the index of an array. The return value is context sensitive, so if called in list context, a hash ref or array ref will be dereferenced.</p>

<pre>    OO:
       @hosts     = $config-&gt;('db.hosts.session');
       $hosts_ref = $config-&gt;('db.hosts.session');
       $host_1    = $config-&gt;('db.hosts.session.0');
    Functional:
       @hosts     = C('db.hosts.session');
       $hosts_ref = C('db.hosts.session');
       $host_1    = C('db.hosts.session.0');
</pre>
<p>These lookups are memo'ised, so lookups are fast.</p>
<p>If the specified key is not found, then an error is thrown.</p> <h2>MINIMISING MEMORY USE</h2>
<p>The more configuration data you load, the more memory you use. In order to keep the memory use as low as possible for mod_perl (or other forking applications), the configuration data should be loaded at startup in the parent process.</p>
<p>As long as the data is never changed by the children, the configuration hash will be stored in shared memory, rather than there being a separate copy in each child process.</p>
<p>(See &lt;http://search.cpan.org/~pgollucci/mod_perl-2.0.3/docs/user/performance/mpm.pod&gt;)</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new()&quot;</dt> 
<dd> <pre>    $conf = Config::Merge-&gt;new($config_dir);
    </pre> <p><b>new()</b> instantiates a config object, loads the config from the directory specified, and returns the object.</p> </dd> 
<dt>&quot;C()&quot;</dt> 
<dd> <pre>  $val = $config-&gt;C('key1.key2.keyn');
  $val = $config-&gt;C('key1.key2.keyn',$hash_ref);
    </pre> <p>&quot;Config::Merge&quot; objects are overloaded so that this also works:</p>  <pre>  $val = $config-&gt;('key1.key2.keyn');
  $val = $config-&gt;('key1.key2.keyn',$hash_ref);
    </pre> <p>Or, if used in the functional style (see &quot;USING Config::Merge&quot;):</p>  <pre>  $val = C('key1.key2.keyn');
  $val = C('key1.key2.keyn',$hash_ref);
    </pre> <p>&quot;key1&quot; etc can be keys in a hash, or indexes of an array.</p> <p>&quot;C('key1.key2.keyn')&quot; returns everything from &quot;keyn&quot; down, so you can use the return value just as you would any normal Perl variable.</p> <p>The return values are context-sensitive, so if called in list context, an array ref or hash ref will be returned as lists. Scalar values, code refs, regexes and blessed objects will always be returned as themselves.</p> <p>So for example:</p>  <pre>  $password = C('database.main.password');
  $regex    = C('database.main.password_regex');
  @countries = C('lists.countries');
  $countries_array_ref = C('lists.countries');
  etc
    </pre> <p>If called with a hash ref as the second parameter, then that hash ref will be examined, rather than the $config data.</p> </dd> 
<dt>&quot;clone()&quot;</dt> 
<dd>This works exactly the same way as &quot;C()&quot; but it performs a deep clone of the data before returning it. <p>This means that the returned data can be changed without affecting the data stored in the $conf object;</p> <p>The data is deep cloned, using Storable, so the bigger the data, the more performance hit. That said, Storable's dclone is very fast.</p> </dd> 
<dt>&quot;register_loader()&quot;</dt> 
<dd> <pre>    Config::Merge-&gt;register_loader( 'Config::Merge::XYZ');
    Config::Merge-&gt;register_loader( 'Config::Merge::XYZ' =&gt; 'xyz','xxx');
    </pre> <p>By default, &quot;Config::Merge&quot; uses the &quot;Config::Any&quot; plugins to support YAML, JSON, INI, XML, Perl and Config::General configuration files, using the standard file extensions to recognise the file type. (See &quot;CONFIG TREE LAYOUT&quot;).</p> <p>If you would like to change the handler for an extension (eg, you want &quot;.conf&quot; and &quot;.cnf&quot; files to be treated as YAML), do the following:</p>  <pre>    Config::Merge-&gt;register_loader ('Config::Any::YAML' =&gt; 'conf', 'cnf');
    </pre> <p>If you would like to add a new config style, then your module should have two methods: &quot;extensions()&quot; (which returns a list of the extensions it handles), and &quot;load()&quot; which accepts the name of the file to load, and returns a hash ref containing the data in the file. See Config::Any for details.</p> <p>Alternatively, you can specify the extensions when you load it:</p>  <pre>    Config::Merge-&gt;register_loader ('My::Merge' =&gt; 'conf', 'cnf');
    </pre> </dd> 
<dt>&quot;load_config()&quot;</dt> 
<dd> <pre>    $config-&gt;load_config();
    </pre> <p>Will reload the config files located in the directory specified at object creation (see &quot;<b>new()</b>&quot;).</p> <p>BEWARE : If you are using this in a mod_perl environment, you will lose the benefit of shared memory by calling this in a child process <br/> - each child will have its own copy of the data. See &quot;MINIMISING MEMORY USE&quot;.</p> <p>Returns the config hash ref.</p> </dd> 
<dt>&quot;clear_cache()&quot;</dt> 
<dd> <pre>    $config-&gt;clear_cache();
    </pre> <p>Config data is generally not supposed to be changed at runtime. However, if you do make changes, you may get inconsistent results, because lookups are cached.</p> <p>For instance:</p>  <pre>    print $config-&gt;C('db.hosts.session');  # Caches this lookup
    &gt; &quot;host1 host2 host3&quot;
    $data = $config-&gt;C('db.hosts');
    $data-&gt;{session} = 123;
    print $config-&gt;C('db.hosts.session'); # uses cached value
    &gt; &quot;host1 host2 host3&quot;
    $config-&gt;clear_cache();
    print $config-&gt;C('db.hosts.session'); # uses actual value
    &gt; &quot;123&quot;
    </pre> </dd> 
<dt>&quot;import()&quot;</dt> 
<dd>&quot;import()&quot; will normally be called automatically when you &quot;use Config::Merge&quot;. However, you may want to do this:  <pre>    use Config::Merge();
    Config::Merge-&gt;register_loader('My::Plugin' =&gt; 'ext');
    Config::Merge-&gt;import('My::Config' =&gt; '/path/to/config/dir');
    </pre> <p>If called with two params: $config_class and $config_dir, it generates the new class (which inherits from Config::Merge) specified in $config_class, creates a new object of that class and creates 4 subs:</p> </dd>
</dl> <dl> 
<dt>&quot;C()&quot;</dt> 
<dd> <pre>    As a function:
        C('keys...')
    is the equivalent of:
        $config-&gt;C('keys...');
    </pre> </dd> 
<dt>&quot;clone()&quot;</dt> 
<dd> <pre>    As a function:
        clone('keys...')
    is the equivalent of:
        $config-&gt;clone('keys...');
    </pre> </dd> 
<dt>&quot;object()&quot;</dt> 
<dd> <pre>    $config = My::Config-&gt;object();
    </pre> <p>Returns the $config object,</p> </dd> 
<dt>&quot;import()&quot;</dt> 
<dd>When you use your generated config class, it exports the &quot;C()&quot; sub into your package:  <pre>    use My::Config;
    $hosts = C('db.hosts.session');
    </pre> </dd>
</dl>  <h2>ADVANCED USAGE</h2>
<p>The items in the section allow you to customise how Config::Merge loads your data. You may never need them.</p>
<p>You can:</p>
<ul> <li>Override array values</li> <li>Skip the loading of parts of your config tree</li> <li>Specify which files / dirs are local</li> <li>Specify how to translate a file / dir name into a key</li> <li>Change order in which files are loaded</li> <li>See debug output</li>
</ul>
<dl> 
<dt>Overriding array values</dt> 
<dd>Overriding hash values is easy, however arrays are more complex. it may be simpler to copy and paste and edit the array you want to change locally. <p>However, if your array is too long, and you want to make small changes, then you can use the following:</p> <p>In the main config:</p>  <pre>    {
      cron =&gt; [qw( job1 job2 job3 job4)]
    }
    </pre> <p>In the local file</p>  <pre>    {
      cron =&gt; {
        '3'  =&gt; 'newjob4',      # changes 'job4' -&gt; 'newjob4'
        '!'  =&gt; {               # signals an array override
             '-' =&gt; [1],        # deletes 'job2'
             '+' =&gt; ['job5'],   # appends 'job5'
          OR '+' =&gt; {           # inserts 'job3a' after 'job3'
                 2 =&gt; 'job3a'
             }
        }
    }
    </pre> </dd>
</dl> <ul> <li>The override has to be a hash, with at least this structure <br/> &quot;{ '!' =&gt; {} }&quot; to signal an array override</li> <li>Any other keys with integers are treated as indexes and are used to change the value at that index in the original array</li> <li>The '-' key should contain an array ref, with the indexes of the elements to remove from the array.</li> <li>If the '+' key contains an array ref, then its contents are appended to the original array.</li> <li>If the '+' key contains a hash ref, then each value is inserted into the original array at the index given in the key</li> <li>Indexes are zero based, just as in Perl.</li>
</ul> 
<dl> 
<dt>&quot;skip()&quot;</dt> 
<dd> <pre>    $c = Config::Merge-&gt;new(
            path  =&gt; '/path/to/config',
            skip  =&gt; qr/regex/,
                     | [ qr/regex1/, qr/regex2/...]
                     | {  name1 =&gt; 1, name2 =&gt; 2}
                     | sub {}
    );
    </pre> <p>&quot;skip()&quot; allows you to skip the loading of parts of your config tree. For instance, if you don't need a list of cron jobs when running your web server, you can skip it.</p> <p>The decision is made based on the path to that value, eg 'app.db.hosts' rather than on filenames. Also, the check is only performed for each new directory or filename - it doesn't check the data within each file.</p> <p>To use &quot;skip()&quot;, you can either subclass it, or pass in a parameter to new:</p> </dd>
</dl> <dl> 
<dt>&quot;qr/regex/&quot; or &quot;[qr/regex1/, qr/regex2]&quot;</dt> 
<dd>Each regex will be checked against the key path, and if it matches then the loading of that tree will be skipped</dd> 
<dt>&quot;{key_path =&gt; 1}&quot;</dt> 
<dd>If the key path exists in the hash, then loading will be skipped</dd> 
<dt>&quot;sub {}&quot; or subclassed &quot;skip&quot;</dt> 
<dd> <pre>   sub {
       my ($self,$key_path) = @_;
       ...make decision...
       return 1 | 0;
   }
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;is_local()&quot;</dt> 
<dd> <pre>    $c = Config::Merge-&gt;new(
            path     =&gt; '/path/to/config',
            is_local =&gt; qr/regex/,
                        | [ qr/regex1/, qr/regex2/...]
                        | {  name1 =&gt; 1, name2 =&gt; 2}
                        | sub {}
    );
    </pre> <p>&quot;is_local()&quot; indicates whether a file or dir should be considered part of the main config (and thus loaded normally) or part of the local config (and thus merged into the main config).</p> <p>The decision is made based on the name of the file / dir, without any extension.</p> <p>To use &quot;is_local()&quot;, you can either subclass it, or pass in a parameter to new:</p> </dd>
</dl> <dl> 
<dt>&quot;qr/regex/&quot; or &quot;[qr/regex1/, qr/regex2]&quot;</dt> 
<dd>Each regex will be checked against the file/dir name, and if it matches then that tree will be merged</dd> 
<dt>&quot;{filename =&gt; 1, dirname =&gt; 1}&quot;</dt> 
<dd>If the file/dir name exists in the hash, then that tree will be merged</dd> 
<dt>&quot;sub {}&quot; or subclassed &quot;is_local&quot;</dt> 
<dd> <pre>   sub {
       my ($self,$name) = @_;
       ...make decision...
       return 1 | 0;
   }
    </pre> </dd>
</dl> <p>See &quot;EXAMPLE USING <b>is_local()</b> AND <b>load_as()</b>&quot;.</p> <dl> 
<dt>&quot;load_as()&quot;</dt> 
<dd> <pre>    $c = Config::Merge-&gt;new(
            path     =&gt; '/path/to/config',
            load_as  =&gt; qr/(regex)/,
                        | sub {}
    );
    </pre> <p>&quot;load_as()&quot; returns the name of the key to use when loading the file / dir. By default, it returns the $name for main config files, or '' for local files.</p> <p>The decision is made based on the name of the file / dir, without any extension.</p> <p>If &quot;load_as()&quot; returns an empty string, then each key in the file/tree is merged separately. This is how the &quot;local.*&quot; files work by default. See &quot;OVERRIDING CONFIG LOCALLY&quot;.</p> <p>For instance:</p>  <pre>   main.yaml:
     key1:  value
     key2:  value
   db.yaml:
     key3:  value
     key4:  value
   local.yaml:
     main:
        key1: new_value
     db:
        key4: new_value
    </pre> <p>To use &quot;load_as()&quot;, you can either subclass it, or pass in a parameter to new:</p> </dd>
</dl> <dl> 
<dt>&quot;qr/(regex)/&quot;</dt> 
<dd>The regex will be checked against the file/dir name, and if it matches then it returns the string captured in the regex, otherwise it returns the original name.</dd> 
<dt>&quot;sub {}&quot; or subclassed &quot;is_local&quot;</dt> 
<dd> <pre>   sub {
       my ($self,$name,$is_local) = @_;
       ...make decision...
       return 'string';   # string is used as the keyname
       return '';         # acts like local.* (see above)
       return undef;      # don't load this file/dir
   }
    </pre> </dd>
</dl> <p>Also, see &quot;EXAMPLE USING <b>is_local()</b> AND <b>load_as()</b>&quot;.</p> <dl> 
<dt>EXAMPLE USING &quot;is_local()&quot; AND &quot;load_as()&quot;</dt> 
<dd>For instance, instead of using &quot;local.*&quot; files, you may want to keep versioned copies of local configs for different machines, and so use:  <pre>   app.yaml
   app-(dev1.domain.com).yaml
   app-(dev2.domain.com).yaml
    </pre> <p>You would implement this as follows:</p>  <pre>    my $config = Config::Merge-&gt;new(
        path        =&gt; '/path/to/config',
        # If matches 'xxx-(yyy)'
        is_local    =&gt; sub {
            my ( $self, $name ) = @_;
            return $name=~/- [(] .+ [)]/x ? 1 : 0;
        },
        # If local and matches 'xxx-(hostname)', return xxx
        load_as =&gt; sub {
            my ( $self, $name, $is_local ) = @_;
            if ($is_local) {
                if ( $name=~/(.*) - [(] ($hostname) [)] /x ) {
                    return  $1;
                }
                return undef;
            }
            return $name;
        }
    );
    </pre> <p>See &quot;examples/advanced.pl&quot; for a working illustration.</p> </dd> 
<dt>&quot;sort()&quot;</dt> 
<dd> <pre>    $c = Config::Merge-&gt;new(
            path   =&gt; '/path/to/config',
            sort   =&gt; sub {}
    );
    </pre> <p>By default, directory entries are sorted alphabetically, with directories before filenames.</p> <p>This would be the order for these directory entries:</p>  <pre>  api/
  api-(dev1)/
  api.yaml
  api-(dev1).yaml
    </pre> <p>To override this, you can subclass &quot;sort()&quot; or pass it in as a parameter to new:</p>  <pre>   sub {
       my ($self,$names_array_ref) = @_
       ...sort...
       return $names_array_ref;
   }
    </pre> </dd> 
<dt>&quot;debug()&quot;</dt> 
<dd> <pre>    my $config = Config::Merge-&gt;new(
        path        =&gt; '/path/to/config',
        debug       =&gt; 1 | 0
    );
    </pre> <p>If &quot;debug&quot; is true, then Config::Merge prints out an explanation of what it is doing on STDERR.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Storable, Config::Any, Config::Any::YAML, Config::Any::JSON, Config::Any::INI, Config::Any::XML, Config::Any::General</p> <h2>THANKS</h2>
<p>Thanks to Hasanuddin Tamir [HASANT] for vacating the Config::Merge namespace, which allowed me to rename Config::Loader to the more meaningful Config::Merge.</p>
<p>His version of Config::Merge can be found in &lt;http://backpan.cpan.org/modules/by-authors/id/H/HA/HASANT/&gt;.</p>
<p>Thanks to Joel Bernstein and Brian Cassidy for the interface to the various configuration modules. Also to Ewan Edwards for his suggestions about how to make Config::Merge more flexible.</p> <h2>BUGS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &lt;http://github.com/clintongormley/ConfigMerge/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Clinton Gormley, &lt;clinton@traveljury.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2010 by Clinton Gormley</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
