---
title: "Catalyst::Manual::Tutorial::10_Appendices(3)"
name: "catalyst-manual-tutorial-10_appendices"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial-10_appendices/"
description: "Catalyst::Manual::Tutorial::10_Appendices – Catalyst Tutorial - Chapter 10: Appendices"
---

<p>Catalyst::Manual::Tutorial::10_Appendices – Catalyst Tutorial - Chapter 10: Appendices</p> <h2>OVERVIEW</h2>
<p>This is <b>Chapter 10 of 10</b> for the Catalyst tutorial.</p>
<p>Tutorial Overview</p>
<dl> 
<dt>1.</dt> 
<dd>Introduction</dd> 
<dt>2.</dt> 
<dd>Catalyst Basics</dd> 
<dt>3.</dt> 
<dd>More Catalyst Basics</dd> 
<dt>4.</dt> 
<dd>Basic CRUD</dd> 
<dt>5.</dt> 
<dd>Authentication</dd> 
<dt>6.</dt> 
<dd>Authorization</dd> 
<dt>7.</dt> 
<dd>Debugging</dd> 
<dt>8.</dt> 
<dd>Testing</dd> 
<dt>9.</dt> 
<dd>Advanced CRUD</dd> 
<dt>10.</dt> 
<dd><b>10_Appendices</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This chapter of the tutorial provides supporting information relevant to the Catalyst tutorial.</p> <h2>APPENDIX 1: CUT AND PASTE FOR POD-BASED EXAMPLES</h2>
<p>You may notice that Pod indents example code with four spaces. This section provides some quick advice to &quot;un-indent&quot; this text in common editors.</p> <h3>&quot;Un-indenting&quot; with Vi/Vim</h3>
<p>When cutting and pasting multi-line text from Pod-based documents, the following vi/vim regexs can be helpful to &quot;un-indent&quot; the inserted text (do NOT type the quotes, they are only included to show spaces in the regex patterns). <i>Note that all 3 of the regexs end in 4 spaces</i>:</p>
<ul> <li>&quot;:0,$s/^ &quot; <p>Removes four leading spaces from the entire file (from the first line, 0, to the last line, &quot;$&quot;).</p> </li> <li>&quot;%s/^ &quot; <p>A shortcut for the previous item (&quot;%&quot; specifies the entire file; so this removes four leading spaces from every line).</p> </li> <li>&quot;:.,$s/^ &quot; <p>Removes the first four spaces from the line the cursor is on at the time the regex command is executed (&quot;.&quot;) to the last line of the file.</p> </li> <li>&quot;:.,44s/^ &quot; <p>Removes four leading space from the current line through line 44 (obviously adjust the 44 to the appropriate value in your example).</p> </li>
</ul> <h3>&quot;Un-indenting&quot; with Emacs</h3>
<p>Although the author has not used Emacs for many years (apologies to the Emacs fans out there), here is a quick hint to get you started. To replace the leading spaces of every line in a file, use:</p>

<pre>    M-x replace-regexp&lt;RET&gt;
    Replace regexp: ^    &lt;RET&gt;
    with: &lt;RET&gt;
</pre>
<p>All of that will occur on the single line at the bottom of your screen. Note that &quot;&lt;RET&gt;&quot; represents the return key/enter. Also, there are four spaces after the &quot;^&quot; on the &quot;Replace regexp:&quot; line and no spaces entered on the last line.</p>
<p>You can limit the replacement operation by selecting text first (depending on your version of Emacs, you can either use the mouse or experiment with commands such as &quot;C-SPC&quot; to set the mark at the cursor location and &quot;C-&lt;&quot; and &quot;C-&gt;&quot; to set the mark at the beginning and end of the file respectively.</p>
<p>Also, Stefan Kangas sent in the following tip about an alternate approach using the command &quot;indent-region&quot; to redo the indentation for the currently selected region (adhering to indent rules in the current major mode). You can run the command by typing M-x indent-region or pressing the default keybinding C-M-\ in cperl-mode. Additional details can be found here:</p>
<p>&lt;https://www.gnu.org/software/emacs/manual/html_node/emacs/Indentation-Commands.html&gt;</p> <h2>APPENDIX 2: USING POSTGRESQL AND MYSQL</h2>
<p>The main database used in this tutorial is the very simple yet powerful SQLite &lt;https://www.sqlite.org&gt;. This section provides information that can be used to &quot;convert&quot; the tutorial to use PostgreSQL &lt;https://www.postgresql.org&gt; and MySQL &lt;https://dev.mysql.com&gt;. However, note that part of the beauty of the MVC architecture is that very little database-specific code is spread throughout the system (at least when MVC is &quot;done right&quot;). Consequently, converting from one database to another is relatively painless with most Catalyst applications. In general, you just need to adapt the schema definition &quot;.sql&quot; file you use to initialize your database and adjust a few configuration parameters.</p>
<p>Also note that the purpose of the data definition statements for this section are not designed to take maximum advantage of the various features in each database for issues such as referential integrity and field types/constraints.</p> <h3>PostgreSQL</h3>
<p>Use the following steps to adapt the tutorial to PostgreSQL. Thanks to Caelum (Rafael Kitover) for assistance with the most recent updates, and Louis Moore, Marcello Romani and Tom Lanyon for help with earlier versions.</p>
<dl> 
<dt>•</dt> 
<dd>Chapter 3: More Catalyst Basics</dd>
</dl> <ul> <li>Install the PostgreSQL server and client and DBD::Pg: <p>If you are following along in Debian 6, you can quickly install these items via this command:</p>  <pre>    sudo aptitude install postgresql libdbd-pg-perl libdatetime-format-pg-perl
    </pre> <p>To configure the permissions, you can open <i>/etc/postgresql/8.3/main/pg_hba.conf</i> and change this line (near the bottom):</p>  <pre>    # &quot;local&quot; is for Unix domain socket connections only
    local   all         all                               ident sameuser
    </pre> <p>to:</p>  <pre>    # &quot;local&quot; is for Unix domain socket connections only
    local   all         all                               trust
    </pre> <p>And then restart PostgreSQL:</p>  <pre>    sudo /etc/init.d/postgresql-8.3 restart
    </pre> </li> <li>Create the database and a user for the database (note that we are using &quot;&lt;catalyst&gt;&quot; to represent the hidden password of &quot;catalyst&quot;):  <pre>    $ sudo -u postgres createuser -P catappuser
    Enter password for new role: &lt;catalyst&gt;
    Enter it again: &lt;catalyst&gt;
    Shall the new role be a superuser? (y/n) n
    Shall the new role be allowed to create databases? (y/n) n
    Shall the new role be allowed to create more new roles? (y/n) n
    CREATE ROLE
    $ sudo -u postgres createdb -O catappuser catappdb
    CREATE DATABASE
    </pre> </li> <li>Create the &quot;.sql&quot; file and load the data:</li>
</ul> <ul> <li>Open the <i>myapp01_psql.sql</i> in your editor and enter:  <pre>    --
    -- Drops just in case you are reloading
    ---
    DROP TABLE IF EXISTS books CASCADE;
    DROP TABLE IF EXISTS authors CASCADE;
    DROP TABLE IF EXISTS book_authors CASCADE;
    DROP TABLE IF EXISTS users CASCADE;
    DROP TABLE IF EXISTS roles CASCADE;
    DROP TABLE IF EXISTS user_roles CASCADE;
    --
    -- Create a very simple database to hold book and author information
    --
    CREATE TABLE books (
        id          SERIAL PRIMARY KEY,
        title       TEXT ,
        rating      INTEGER,
        -- Manually add these later
        -- created     TIMESTAMP NOT NULL DEFAULT now(),
        -- updated     TIMESTAMP
    );
    CREATE TABLE authors (
        id          SERIAL PRIMARY KEY,
        first_name  TEXT,
        last_name   TEXT
    );
    -- 'book_authors' is a many-to-many join table between books &amp; authors
    CREATE TABLE book_authors (
        book_id     INTEGER REFERENCES books(id) ON DELETE CASCADE ON UPDATE CASCADE,
        author_id   INTEGER REFERENCES authors(id) ON DELETE CASCADE ON UPDATE CASCADE,
        PRIMARY KEY (book_id, author_id)
    );
    ---
    --- Load some sample data
    ---
    INSERT INTO books (title, rating) VALUES ('CCSP SNRS Exam Certification Guide', 5);
    INSERT INTO books (title, rating) VALUES ('TCP/IP Illustrated, Volume 1', 5);
    INSERT INTO books (title, rating) VALUES ('Internetworking with TCP/IP Vol.1', 4);
    INSERT INTO books (title, rating) VALUES ('Perl Cookbook', 5);
    INSERT INTO books (title, rating) VALUES ('Designing with Web Standards', 5);
    INSERT INTO authors (first_name, last_name) VALUES ('Greg', 'Bastien');
    INSERT INTO authors (first_name, last_name) VALUES ('Sara', 'Nasseh');
    INSERT INTO authors (first_name, last_name) VALUES ('Christian', 'Degu');
    INSERT INTO authors (first_name, last_name) VALUES ('Richard', 'Stevens');
    INSERT INTO authors (first_name, last_name) VALUES ('Douglas', 'Comer');
    INSERT INTO authors (first_name, last_name) VALUES ('Tom', 'Christiansen');
    INSERT INTO authors (first_name, last_name) VALUES ('Nathan', 'Torkington');
    INSERT INTO authors (first_name, last_name) VALUES ('Jeffrey', 'Zeldman');
    INSERT INTO book_authors VALUES (1, 1);
    INSERT INTO book_authors VALUES (1, 2);
    INSERT INTO book_authors VALUES (1, 3);
    INSERT INTO book_authors VALUES (2, 4);
    INSERT INTO book_authors VALUES (3, 5);
    INSERT INTO book_authors VALUES (4, 6);
    INSERT INTO book_authors VALUES (4, 7);
    INSERT INTO book_authors VALUES (5, 8);
    </pre> </li> <li>Load the data:  <pre>    $ psql -U catappuser -W catappdb -f myapp01_psql.sql
    Password for user catappuser:
    psql:myapp01_psql.sql:8: NOTICE:  CREATE TABLE will create implicit sequence &quot;books_id_seq&quot; for serial column &quot;books.id&quot;
    psql:myapp01_psql.sql:8: NOTICE:  CREATE TABLE / PRIMARY KEY will create implicit index &quot;books_pkey&quot; for table &quot;books&quot;
    CREATE TABLE
    psql:myapp01_psql.sql:15: NOTICE:  CREATE TABLE / PRIMARY KEY will create implicit index &quot;book_authors_pkey&quot; for table &quot;book_authors&quot;
    CREATE TABLE
    psql:myapp01_psql.sql:21: NOTICE:  CREATE TABLE will create implicit sequence &quot;authors_id_seq&quot; for serial column &quot;authors.id&quot;
    psql:myapp01_psql.sql:21: NOTICE:  CREATE TABLE / PRIMARY KEY will create implicit index &quot;authors_pkey&quot; for table &quot;authors&quot;
    CREATE TABLE
    INSERT 0 1
    INSERT 0 1
    INSERT 0 1
    ...
    </pre> </li> <li>Make sure the data loaded correctly:  <pre>    $ psql -U catappuser -W catappdb
    Password for user catappuser: &lt;catalyst&gt;
    Welcome to psql 8.3.7, the PostgreSQL interactive terminal.
    Type:  \copyright for distribution terms
           \h for help with SQL commands
           \? for help with psql commands
           \g or terminate with semicolon to execute query
           \q to quit
    catappdb=&gt; \dt
                 List of relations
     Schema |     Name     | Type  |   Owner
    --------+--------------+-------+------------
     public | authors      | table | catappuser
     public | book_authors | table | catappuser
     public | books        | table | catappuser
    (3 rows)
    catappdb=&gt; select * from books;
     id |               title                | rating
    ----+------------------------------------+--------
      1 | CCSP SNRS Exam Certification Guide |      5
      2 | TCP/IP Illustrated, Volume 1       |      5
      3 | Internetworking with TCP/IP Vol.1  |      4
      4 | Perl Cookbook                      |      5
      5 | Designing with Web Standards       |      5
    (5 rows)
    catappdb=&gt;
    </pre> </li>
</ul> 
<ul> <li>After the steps where you:  <pre>    edit lib/MyApp.pm
    create lib/MyAppDB.pm
    create lib/MyAppDB/Book.pm
    create lib/MyAppDB/Author.pm
    create lib/MyAppDB/BookAuthor.pm
    </pre> </li> <li>Generate the model using the Catalyst &quot;_create.pl&quot; script:  <pre>    $ rm lib/MyApp/Model/DB.pm   # Delete just in case already there
    $ script/myapp_create.pl model DB DBIC::Schema MyApp::Schema \
        create=static components=TimeStamp,PassphraseColumn \
        'dbi:Pg:dbname=catappdb' 'catappuser' 'catalyst' '{ AutoCommit =&gt; 1 }'
    </pre> </li>
</ul> 
<ul> <li>Chapter 4: Basic CRUD <p>Add Datetime Columns to Our Existing Books Table</p>  <pre>    $ psql -U catappuser -W catappdb
    ...
    catappdb=&gt; ALTER TABLE books ADD created TIMESTAMP NOT NULL DEFAULT now();
    ALTER TABLE
    catappdb=&gt; ALTER TABLE books ADD updated TIMESTAMP;
    ALTER TABLE
    catappdb=&gt; \q
    </pre> <p>Re-generate the model using the Catalyst &quot;_create.pl&quot; script:</p>  <pre>    $ script/myapp_create.pl model DB DBIC::Schema MyApp::Schema \
        create=static components=TimeStamp,PassphraseColumn \
        'dbi:Pg:dbname=catappdb' 'catappuser' 'catalyst' '{ AutoCommit =&gt; 1 }'
    </pre> </li> <li>Chapter 5: Authentication</li>
</ul> <ul> <li>Create the &quot;.sql&quot; file for the user/roles data: <p>Open <i>myapp02_psql.sql</i> in your editor and enter:</p>  <pre>    --
    -- Add users and roles tables, along with a many-to-many join table
    --
    CREATE TABLE users (
        id            SERIAL PRIMARY KEY,
        username      TEXT,
        password      TEXT,
        email_address TEXT,
        first_name    TEXT,
        last_name     TEXT,
        active        INTEGER
    );
    CREATE TABLE roles (
        id   SERIAL PRIMARY KEY,
        role TEXT
    );
    CREATE TABLE user_roles (
        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE ON UPDATE CASCADE,
        role_id INTEGER REFERENCES roles(id) ON DELETE CASCADE ON UPDATE CASCADE,
        PRIMARY KEY (user_id, role_id)
    );
    --
    -- Load up some initial test data
    --
    INSERT INTO users (username, password, email_address, first_name, last_name, active)
        VALUES ('test01', 'mypass', 't01@na.com', 'Joe',  'Blow', 1);
    INSERT INTO users (username, password, email_address, first_name, last_name, active)
        VALUES ('test02', 'mypass', 't02@na.com', 'Jane', 'Doe',  1);
    INSERT INTO users (username, password, email_address, first_name, last_name, active)
        VALUES ('test03', 'mypass', 't03@na.com', 'No',   'Go',   0);
    INSERT INTO roles (role) VALUES ('user');
    INSERT INTO roles (role) VALUES ('admin');
    INSERT INTO user_roles VALUES (1, 1);
    INSERT INTO user_roles VALUES (1, 2);
    INSERT INTO user_roles VALUES (2, 1);
    INSERT INTO user_roles VALUES (3, 1);
    </pre> </li> <li>Load the data:  <pre>    $ psql -U catappuser -W catappdb -f myapp02_psql.sql
    Password for user catappuser: &lt;catalyst&gt;
    psql:myapp02_psql.sql:13: NOTICE:  CREATE TABLE will create implicit sequence &quot;users_id_seq&quot; for serial column &quot;users.id&quot;
    psql:myapp02_psql.sql:13: NOTICE:  CREATE TABLE / PRIMARY KEY will create implicit index &quot;users_pkey&quot; for table &quot;users&quot;
    CREATE TABLE
    psql:myapp02_psql.sql:18: NOTICE:  CREATE TABLE will create implicit sequence &quot;roles_id_seq&quot; for serial column &quot;roles.id&quot;
    psql:myapp02_psql.sql:18: NOTICE:  CREATE TABLE / PRIMARY KEY will create implicit index &quot;roles_pkey&quot; for table &quot;roles&quot;
    CREATE TABLE
    psql:myapp02_psql.sql:24: NOTICE:  CREATE TABLE / PRIMARY KEY will create implicit index &quot;user_roles_pkey&quot; for table &quot;user_roles&quot;
    CREATE TABLE
    INSERT 0 1
    INSERT 0 1
    INSERT 0 1
    INSERT 0 1
    INSERT 0 1
    INSERT 0 1
    INSERT 0 1
    INSERT 0 1
    INSERT 0 1
    </pre> <p>Confirm with:</p>  <pre>    $ psql -U catappuser -W catappdb -c &quot;select * from users&quot;
    Password for user catappuser: &lt;catalyst&gt;
     id | username | password | email_address | first_name | last_name | active
    ----+----------+----------+---------------+------------+-----------+--------
      1 | test01   | mypass   | t01@na.com    | Joe        | Blow      |      1
      2 | test02   | mypass   | t02@na.com    | Jane       | Doe       |      1
      3 | test03   | mypass   | t03@na.com    | No         | Go        |      0
    (3 rows)
    </pre> </li> <li>Modify <i>set_hashed_passwords.pl</i> to match the following (the only difference is the &quot;connect&quot; line):  <pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use MyApp::Schema;
    my $schema = MyApp::Schema-&gt;connect('dbi:Pg:dbname=catappdb', 'catappuser', 'catalyst');
    my @users = $schema-&gt;resultset('Users')-&gt;all;
    foreach my $user (@users) {
        $user-&gt;password('mypass');
        $user-&gt;update;
    }
    </pre> <p>Run the <i>set_hashed_passwords.pl</i> as per the &quot;normal&quot; flow of the tutorial:</p>  <pre>    $ perl -Ilib set_hashed_passwords.pl
    </pre> <p>You can verify that it worked with this command:</p>  <pre>    $ psql -U catappuser -W catappdb -c &quot;select * from users&quot;
    </pre> </li>
</ul>  <h3>MySQL</h3>
<p>Use the following steps to adapt the tutorial to MySQL. Thanks to Jim Howard for the help and Zsolt Zemancsik for the up to date fixes.</p>
<dl> 
<dt>•</dt> 
<dd>Chapter 3: Catalyst Basics</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Install the required software:</dd>
</dl> <ul> <li>The MySQL database server and client utility.</li> <li>The Perl DBD::MySQL module</li>
</ul> <p>For CentOS users (see Catalyst::Manual::Installation::CentOS4), you can use the following commands to install the software and start the MySQL daemon:</p>

<pre>    yum -y install mysql mysql-server
    service mysqld start
</pre>
<p>For Debian users you can use the following commands to install the software and start the MySQL daemon:</p>

<pre>    apt-get install mysql-client mysql-server
    /etc/init.d/mysql start
</pre>
<p><b>NOTE:</b> The tutorial is based on Foreign Keys in database which is supported by InnoDB. Only MySQL 5.0 and above supports InnoDB storage Engine so you need to have InnoDB support in you MySQL. You can simply figure out that your install supports it or not:</p>

<pre>    # mysql -u root -p
    Enter password:
    Welcome to the MySQL monitor.  Commands end with ; or \g.
    Type 'help;' or '\h' for help. Type '\c' to clear the current input
    statement.
    mysql&gt; SHOW VARIABLES LIKE 'have_innodb';
    +---------------+-------+
    | Variable_name | Value |
    +---------------+-------+
    | have_innodb   | YES   |
    +---------------+-------+
    1 row in set (0.01 sec)
    mysql&gt; exit
    Bye
</pre>
<p>If the Value is &quot;YES&quot; you can use your setup (Debian based mysql supports it by default). Else, you need to configure your my.cnf or start your MySQL daemon without --skip-innodb option.</p> <ul> <li>Create the database and set the permissions:  <pre>    # mysql -u root -p
    Enter password:
    Welcome to the MySQL monitor.  Commands end with ; or \g.
    Type 'help;' or '\h' for help. Type '\c' to clear the current input statement.
    mysql&gt; CREATE DATABASE `myapp`;
    Query OK, 1 row affected (0.01 sec)
    mysql&gt; GRANT ALL PRIVILEGES ON myapp.* TO 'tutorial'@'localhost' IDENTIFIED BY 'yourpassword';
    Query OK, 0 rows affected (0.00 sec)
    mysql&gt; FLUSH PRIVILEGES;
    Query OK, 0 rows affected (0.00 sec)
    mysql&gt; exit
    Bye
    </pre> </li> <li>Create the &quot;.sql&quot; file and load the data:</li>
</ul> <ul> <li>Open the <i>myapp01_mysql.sql</i> in your editor and enter:  <pre>    --
    -- Create a very simple database to hold book and author information
    --
    CREATE TABLE IF NOT EXISTS `books` (
        `id` int(11) NOT NULL AUTO_INCREMENT,
        `title` text CHARACTER SET utf8,
        `rating` int(11) DEFAULT NULL,
        PRIMARY KEY (`id`)
    ) ENGINE=InnoDB  DEFAULT CHARSET=utf8;
    -- 'book_authors' is a many-to-many join table between books &amp; authors
    CREATE TABLE IF NOT EXISTS `book_authors` (
        `book_id` int(11) NOT NULL DEFAULT '0',
        `author_id` int(11) NOT NULL DEFAULT '0',
        PRIMARY KEY (`book_id`,`author_id`),
        KEY `author_id` (`author_id`)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8;
    CREATE TABLE IF NOT EXISTS `authors` (
        `id` int(11) NOT NULL AUTO_INCREMENT,
        `first_name` text CHARACTER SET utf8,
        `last_name` text CHARACTER SET utf8,
        PRIMARY KEY (`id`)
    ) ENGINE=InnoDB  DEFAULT CHARSET=utf8;
    ---
    --- Load some sample data
    ---
    INSERT INTO `books` (`id`, `title`, `rating`) VALUES
    (1, 'CCSP SNRS Exam Certification Guide', 5),
    (2, 'TCP/IP Illustrated, Volume 1', 5),
    (3, 'Internetworking with TCP/IP Vol.1', 4),
    (4, 'Perl Cookbook', 5),
    (5, 'Designing with Web Standards', 5);
    INSERT INTO `book_authors` (`book_id`, `author_id`) VALUES
    (1, 1),
    (1, 2),
    (1, 3),
    (2, 4),
    (3, 5),
    (4, 6),
    (4, 7),
    (5, 8);
    INSERT INTO `authors` (`id`, `first_name`, `last_name`) VALUES
    (1, 'Greg', 'Bastien'),
    (2, 'Sara', 'Nasseh'),
    (3, 'Christian', 'Degu'),
    (4, 'Richard', 'Stevens'),
    (5, 'Douglas', 'Comer'),
    (6, 'Tom', 'Christiansen'),
    (7, 'Nathan', 'Torkington'),
    (8, 'Jeffrey', 'Zeldman');
    ALTER TABLE `book_authors`
    ADD CONSTRAINT `book_author_ibfk_2` FOREIGN KEY (`author_id`) REFERENCES `authors` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
    ADD CONSTRAINT `book_author_ibfk_1` FOREIGN KEY (`book_id`) REFERENCES `books` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;
    </pre> </li> <li>Load the data:  <pre>    mysql -u tutorial -p myapp &lt; myapp01_mysql.sql
    </pre> </li> <li>Make sure the data loaded correctly:  <pre>    $ mysql -u tutorial -p myapp
    Reading table information for completion of table and column names
    You can turn off this feature to get a quicker startup with -A
    Welcome to the MySQL monitor.  Commands end with ; or \g.
    Type 'help;' or '\h' for help. Type '\c' to clear the buffer.
    mysql&gt; show tables;
    +-----------------+
    | Tables_in_myapp |
    +-----------------+
    | authors         |
    | book_authors    |
    | books           |
    +-----------------+
    3 rows in set (0.00 sec)
    mysql&gt; select * from books;
    +----+------------------------------------+--------+
    | id | title                              | rating |
    +----+------------------------------------+--------+
    |  1 | CCSP SNRS Exam Certification Guide |      5 |
    |  2 | TCP/IP Illustrated, Volume 1       |      5 |
    |  3 | Internetworking with TCP/IP Vol.1  |      4 |
    |  4 | Perl Cookbook                      |      5 |
    |  5 | Designing with Web Standards       |      5 |
    +----+------------------------------------+--------+
    5 rows in set (0.00 sec)
    mysql&gt;
    </pre> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Update the model:</dd>
</dl> <ul> <li>Delete the existing model:  <pre>    rm lib/MyApp/Model/MyAppDB.pm
    </pre> </li> <li>Regenerate the model using the Catalyst &quot;_create.pl&quot; script:  <pre>    script/myapp_create.pl model DB DBIC::Schema MyApp::Schema create=static \
        dbi:mysql:myapp 'tutorial' 'yourpassword' '{ AutoCommit =&gt; 1 }'
    </pre> </li>
</ul>  
<dl> 
<dt>•</dt> 
<dd>Chapter 5: Authentication</dd>
</dl> <ul> <li>Create the &quot;.sql&quot; file for the user/roles data: <p>Open <i>myapp02_mysql.sql</i> in your editor and enter:</p>  <pre>    --
    -- Add users and roles tables, along with a many-to-many join table
    --
    CREATE TABLE IF NOT EXISTS `roles` (
        `id` int(11) NOT NULL,
        `role` text CHARACTER SET utf8,
        PRIMARY KEY (`id`)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8;
    CREATE TABLE IF NOT EXISTS `users` (
        `id` int(11) NOT NULL,
        `username` text CHARACTER SET utf8,
        `password` text CHARACTER SET utf8,
        `email_address` text CHARACTER SET utf8,
        `first_name` text CHARACTER SET utf8,
        `last_name` text CHARACTER SET utf8,
        `active` int(11) DEFAULT NULL,
        PRIMARY KEY (`id`)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8;
    CREATE TABLE IF NOT EXISTS `user_roles` (
        `user_id` int(11) NOT NULL DEFAULT '0',
        `role_id` int(11) NOT NULL DEFAULT '0',
        PRIMARY KEY (`user_id`,`role_id`),
        KEY `role_id` (`role_id`)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8;
    --
    -- Load up some initial test data
    --
    INSERT INTO `roles` (`id`, `role`) VALUES
    (1, 'user'),
    (2, 'admin');
    INSERT INTO `users` (`id`, `username`, `password`, `email_address`, `first_name`, `last_name`, `active`) VALUES
    (1, 'test01', 'mypass', 't01@na.com', 'Joe', 'Blow', 1),
    (2, 'test02', 'mypass', 't02@na.com', 'Jane', 'Doe', 1),
    (3, 'test03', 'mypass', 't03@na.com', 'No', 'Go', 0);
    INSERT INTO `user_roles` (`user_id`, `role_id`) VALUES
    (1, 1),
    (2, 1),
    (3, 1),
    (1, 2);
    ALTER TABLE `user_roles
    ADD CONSTRAINT `user_role_ibfk_2` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
    ADD CONSTRAINT `user_role_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;
    </pre> </li> <li>Load the user/roles data:  <pre>    mysql -u tutorial -p myapp &lt; myapp02_mysql.sql
    </pre> </li> <li>Update the model:</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Regenerate the model using the Catalyst &quot;_create.pl&quot; script:  <pre>    script/myapp_create.pl model DB DBIC::Schema MyApp::Schema create=static \
        components=TimeStamp,PassphraseColumn dbi:mysql:myapp 'tutorial' 'yourpassword' '{ AutoCommit =&gt; 1 }'
    </pre> </dd>
</dl> 
<ul> <li>Create the &quot;.sql&quot; file for the hashed password data: <p>Open <i>myapp03_mysql.sql</i> in your editor and enter:</p>  <pre>    --
    -- Convert passwords to SHA-1 hashes
    --
    UPDATE users SET password = '{SSHA}esgz64CpHMo8pMfgIIszP13ft23z/zio04aCwNdm0wc6MDeloMUH4g==' WHERE id = 1;
    UPDATE users SET password = '{SSHA}FpGhpCJus+Ea9ne4ww8404HH+hJKW/fW+bAv1v6FuRUy2G7I2aoTRQ==' WHERE id = 2;
    UPDATE users SET password = '{SSHA}ZyGlpiHls8qFBSbHr3r5t/iqcZE602XLMbkSVRRNl6rF8imv1abQVg==' WHERE id = 3;
    </pre> </li> <li>Load the user/roles data:  <pre>    mysql -u tutorial -p myapp &lt; myapp03_mysql.sql
    </pre> </li>
</ul>  <h2>AUTHOR</h2>
<p>Kennedy Clark, &quot;hkclark@gmail.com&quot;</p>
<p>Feel free to contact the author for any errors or suggestions, but the best way to report issues is via the CPAN RT Bug system at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p>
<p>Copyright 2006-2011, Kennedy Clark, under the Creative Commons Attribution Share-Alike License Version 3.0 (&lt;https://creativecommons.org/licenses/by-sa/3.0/us/&gt;).</p>
