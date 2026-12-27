---
title: "DBD::File::Roadmap(3)"
name: "dbd-file-roadmap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-file-roadmap/"
description: "DBD::File::Roadmap – Planned Enhancements for DBD::File and pure Perl DBD's"
---

<p>DBD::File::Roadmap – Planned Enhancements for DBD::File and pure Perl DBD's</p>
<p>Jens Rehsack - May 2010</p> <h2>SYNOPSIS</h2>
<p>This document gives a high level overview of the future of the DBD::File DBI driver and groundwork for pure Perl DBI drivers.</p><p>The planned enhancements cover features, testing, performance, reliability, extensibility and more.</p><h2>CHANGES AND ENHANCEMENTS</h2> <h3>Features</h3>
<p>There are some features missing we would like to add, but there is no time plan:</p>
<dl> 
<dt>LOCK TABLE</dt> 
<dd>The newly implemented internal common table meta storage area would allow us to implement LOCK TABLE support based on file system &quot;flock ()&quot; support.</dd> 
<dt>Transaction support</dt> 
<dd>While DBD::AnyData recommends explicitly committing by importing and exporting tables, DBD::File might be enhanced in a future version to allow transparent transactions using the temporary tables of SQL::Statement as shadow (dirty) tables. <p>Transaction support will heavily rely on lock table support.</p> </dd> 
<dt>Data Dictionary Persistence</dt> 
<dd>SQL::Statement provides dictionary information when a &quot;CREATE TABLE ...&quot; statement is executed. This dictionary is preserved for some statement handle attribute fetches (as &quot;NULLABLE&quot; or &quot;PRECISION&quot;). <p>It is planned to extend DBD::File to support data dictionaries to work on the tables in it. It is not planned to support one table in different dictionaries, but you can have several dictionaries in one directory.</p> </dd> 
<dt>SQL Engine selecting on connect</dt> 
<dd>Currently the SQL engine selected is chosen during the loading of the module DBI::SQL::Nano. Ideally end users should be able to select the engine used in &quot;DBI-&gt;connect ()&quot; with a special DBD::File attribute.</dd>
</dl>
<p>Other points of view to the planned features (and more features for the SQL::Statement engine) are shown in SQL::Statement::Roadmap.</p> <h3>Testing</h3>
<p>DBD::File and the dependent DBD::DBM requires a lot more automated tests covering API stability and compatibility with optional modules like SQL::Statement.</p> <h3>Performance</h3>
<p>Several arguments for support of features like indexes on columns and cursors are made for DBD::CSV (which is a DBD::File based driver, too). Similar arguments could be made for DBD::DBM, DBD::AnyData, DBD::RAM or DBD::PO etc.</p>
<p>To improve the performance of the underlying SQL engines, a clean re-implementation seems to be required. Currently both engines are prematurely optimized and therefore it is not trivial to provide further optimization without the risk of breaking existing features.</p>
<p>Join the DBI developers IRC channel at &lt;irc://irc.perl.org/dbi&gt; to participate or post to the DBI Developers Mailing List.</p> <h3>Reliability</h3>
<p>DBD::File currently lacks the following points:</p>
<dl> 
<dt>duplicate table names</dt> 
<dd>It is currently possible to access a table quoted with a relative path (a) and additionally using an absolute path (b). If (a) and (b) are the same file that is not recognized (except for flock protection handled by the Operating System) and two independent tables are handled.</dd> 
<dt>invalid table names</dt> 
<dd>The current implementation does not prevent someone choosing a directory name as a physical file name for the table to open.</dd>
</dl> <h3>Extensibility</h3>
<p>I (Jens Rehsack) have some (partially for example only) DBD's in mind:</p>
<dl> 
<dt>DBD::Sys</dt> 
<dd>Derive DBD::Sys from a common code base shared with DBD::File which handles all the emulation DBI needs (as getinfo, SQL engine handling, ...)</dd> 
<dt>DBD::Dir</dt> 
<dd>Provide a DBD::File derived to work with fixed table definitions through the file system to demonstrate how DBI / Pure Perl DBDs could handle databases with hierarchical structures.</dd> 
<dt>DBD::Join</dt> 
<dd>Provide a DBI driver which is able to manage multiple connections to other Databases (as DBD::Multiplex), but allow them to point to different data sources and allow joins between the tables of them:  <pre>  # Example
  # Let table 'lsof' being a table in DBD::Sys giving a list of open files using lsof utility
  # Let table 'dir' being a atable from DBD::Dir
  $sth = $dbh-&gt;prepare( &quot;select * from dir,lsof where path='/documents' and dir.entry = lsof.filename&quot; )
  $sth-&gt;execute(); # gives all open files in '/documents'
  ...
  # Let table 'filesys' a DBD::Sys table of known file systems on current host
  # Let table 'applications' a table of your Configuration Management Database
  #  where current applications (relocatable, with mountpoints for filesystems)
  #  are stored
  $sth = dbh-&gt;prepare( &quot;select * from applications,filesys where &quot; .
                       &quot;application.mountpoint = filesys.mountpoint and &quot;.
                       &quot;filesys.mounted is true&quot; );
  $sth-&gt;execute(); # gives all currently mounted applications on this host
    </pre> </dd>
</dl> <h2>PRIORITIES</h2>
<p>Our priorities are focused on current issues. Initially many new test cases for DBD::File and DBD::DBM should be added to the DBI test suite. After that some additional documentation on how to use the DBD::File API will be provided.</p>
<p>Any additional priorities will come later and can be modified by (paying) users.</p> <h2>RESOURCES AND CONTRIBUTIONS</h2>
<p>See <i>CONTRIBUTING.md</i> for <i>how you can help</i>.</p>
<p>If your company has benefited from DBI, please consider if it could make a donation to The Perl Foundation &quot;DBI Development&quot; fund at &lt;http://dbi.perl.org/donate&gt; to secure future development.</p>
<p>Alternatively, if your company would benefit from a specific new DBI feature, please consider sponsoring it's development through the options listed in the section &quot;Commercial Support from the Author&quot; on &lt;http://dbi.perl.org/support/&gt;.</p>
<p>Using such targeted financing allows you to contribute to DBI development and rapidly get something specific and directly valuable to you in return.</p>
<p>My company also offers annual support contracts for the DBI, which provide another way to support the DBI and get something specific in return. Contact me for details.</p>
<p>Thank you.</p>
