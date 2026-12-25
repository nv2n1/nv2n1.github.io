---

title: "createuser(1)"
name: "createuser"
section: "1"
letter: "c"
url: "/docs/linux/man/1-createuser/"
description: "createuser – define a new PostgreSQL user account"
---

<p>createuser – define a new PostgreSQL user account</p> <h2>SYNOPSIS</h2>
<pre><code>createuser [connection-option...]
    [option...] [username]</code></pre><h2>DESCRIPTION</h2>
<p>createuser creates a new PostgreSQL user (or more precisely, a role). Only superusers and users with CREATEROLE privilege can create new users, so createuser must be invoked by someone who can connect as a superuser or a user with CREATEROLE privilege.</p>
<p>If you wish to create a role with the SUPERUSER, REPLICATION, or BYPASSRLS privilege, you must connect as a superuser, not merely with CREATEROLE privilege. Being a superuser implies the ability to bypass all access permission checks within the database, so superuser access should not be granted lightly. CREATEROLE also conveys very extensive privileges.</p>
<p>createuser is a wrapper around the SQL command <b>CREATE ROLE</b>. There is no effective difference between creating users via this utility and via other methods for accessing the server.</p> <h2>OPTIONS</h2>
<p>createuser accepts the following command-line arguments:</p>
<p><i>username</i></p>
<p>Specifies the name of the PostgreSQL user to be created. This name must be different from all existing roles in this PostgreSQL installation.</p>
<p><b>-a </b><b></b><i>role</i> <br/> <b>--with-admin=</b><b></b><i>role</i></p>
<p>Specifies an existing role that will be automatically added as a member of the new role with admin option, giving it the right to grant membership in the new role to others. Multiple existing roles can be specified by writing multiple <b>-a</b> switches.</p>
<p><b>-c </b><b></b><i>number</i> <br/> <b>--connection-limit=</b><b></b><i>number</i></p>
<p>Set a maximum number of connections for the new user. The default is to set no limit.</p>
<p><b>-d</b> <br/> <b>--createdb</b></p>
<p>The new user will be allowed to create databases.</p>
<p><b>-D</b> <br/> <b>--no-createdb</b></p>
<p>The new user will not be allowed to create databases. This is the default.</p>
<p><b>-e</b> <br/> <b>--echo</b></p>
<p>Echo the commands that createuser generates and sends to the server.</p>
<p><b>-E</b> <br/> <b>--encrypted</b></p>
<p>This option is obsolete but still accepted for backward compatibility.</p>
<p><b>-g </b><b></b><i>role</i> <br/> <b>--member-of=</b><b></b><i>role</i> <br/> <b>--role=</b><b></b><i>role</i> (deprecated)</p>
<p>Specifies the new role should be automatically added as a member of the specified existing role. Multiple existing roles can be specified by writing multiple <b>-g</b> switches.</p>
<p><b>-i</b> <br/> <b>--inherit</b></p>
<p>The new role will automatically inherit privileges of roles it is a member of. This is the default.</p>
<p><b>-I</b> <br/> <b>--no-inherit</b></p>
<p>The new role will not automatically inherit privileges of roles it is a member of.</p>
<p><b>--interactive</b></p>
<p>Prompt for the user name if none is specified on the command line, and also prompt for whichever of the options <b>-d</b>/<b>-D</b>, <b>-r</b>/<b>-R</b>, <b>-s</b>/<b>-S</b> is not specified on the command line. (This was the default behavior up to PostgreSQL 9.1.)</p>
<p><b>-l</b> <br/> <b>--login</b></p>
<p>The new user will be allowed to log in (that is, the user name can be used as the initial session user identifier). This is the default.</p>
<p><b>-L</b> <br/> <b>--no-login</b></p>
<p>The new user will not be allowed to log in. (A role without login privilege is still useful as a means of managing database permissions.)</p>
<p><b>-m </b><b></b><i>role</i> <br/> <b>--with-member=</b><b></b><i>role</i></p>
<p>Specifies an existing role that will be automatically added as a member of the new role. Multiple existing roles can be specified by writing multiple <b>-m</b> switches.</p>
<p><b>-P</b> <br/> <b>--pwprompt</b></p>
<p>If given, createuser will issue a prompt for the password of the new user. This is not necessary if you do not plan on using password authentication.</p>
<p><b>-r</b> <br/> <b>--createrole</b></p>
<p>The new user will be allowed to create, alter, drop, comment on, change the security label for other roles; that is, this user will have CREATEROLE privilege. See role creation for more details about what capabilities are conferred by this privilege.</p>
<p><b>-R</b> <br/> <b>--no-createrole</b></p>
<p>The new user will not be allowed to create new roles. This is the default.</p>
<p><b>-s</b> <br/> <b>--superuser</b></p>
<p>The new user will be a superuser.</p>
<p><b>-S</b> <br/> <b>--no-superuser</b></p>
<p>The new user will not be a superuser. This is the default.</p>
<p><b>-v </b><b></b><i>timestamp</i> <br/> <b>--valid-until=</b><b></b><i>timestamp</i></p>
<p>Set a date and time after which the role's password is no longer valid. The default is to set no password expiry date.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the createuser version and exit.</p>
<p><b>--bypassrls</b></p>
<p>The new user will bypass every row-level security (RLS) policy.</p>
<p><b>--no-bypassrls</b></p>
<p>The new user will not bypass row-level security (RLS) policies. This is the default.</p>
<p><b>--replication</b></p>
<p>The new user will have the REPLICATION privilege, which is described more fully in the documentation for CREATE ROLE (<b><a href="/docs/linux/man/7-create_role/">CREATE_ROLE</a></b>(7)).</p>
<p><b>--no-replication</b></p>
<p>The new user will not have the REPLICATION privilege, which is described more fully in the documentation for CREATE ROLE (<b><a href="/docs/linux/man/7-create_role/">CREATE_ROLE</a></b>(7)). This is the default.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about createuser command line arguments, and exit.</p>
<p>createuser also accepts the following command-line arguments for connection parameters:</p>
<p><b>-h </b><b></b><i>host</i> <br/> <b>--host=</b><b></b><i>host</i></p>
<p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>Specifies the TCP port or local Unix domain socket file extension on which the server is listening for connections.</p>
<p><b>-U </b><b></b><i>username</i> <br/> <b>--username=</b><b></b><i>username</i></p>
<p>User name to connect as (not the user name to create).</p>
<p><b>-w</b> <br/> <b>--no-password</b></p>
<p>Never issue a password prompt. If the server requires password authentication and a password is not available by other means such as a .pgpass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</p>
<p><b>-W</b> <br/> <b>--password</b></p>
<p>Force createuser to prompt for a password (for connecting to the server, not for the password of the new user).</p><p>This option is never essential, since createuser will automatically prompt for a password if the server demands password authentication. However, createuser will waste a connection attempt finding out that the server wants a password. In some cases it is worth typing <b>-W</b> to avoid the extra connection attempt.</p> <h2>ENVIRONMENT</h2>
<p><b>PGHOST</b> <br/> <b>PGPORT</b> <br/> <b>PGUSER</b></p>
<p>Default connection parameters</p>
<p><b>PG_COLOR</b></p>
<p>Specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p>
<p>This utility, like most other PostgreSQL utilities, also uses the environment variables supported by libpq (see Section 32.15).</p> <h2>DIAGNOSTICS</h2>
<p>In case of difficulty, see CREATE ROLE (<b><a href="/docs/linux/man/7-create_role/">CREATE_ROLE</a></b>(7)) and <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1) for discussions of potential problems and error messages. The database server must be running at the targeted host. Also, any default connection settings and environment variables used by the libpq front-end library will apply.</p> <h2>EXAMPLES</h2>
<p>To create a user joe on the default database server:</p>
 <pre>$ <b>createuser joe</b></pre> <p>To create a user joe on the default database server with prompting for some additional attributes:</p>
 <pre>$ <b>createuser --interactive joe</b>
Shall the new role be a superuser? (y/n) <b>n</b>
Shall the new role be allowed to create databases? (y/n) <b>n</b>
Shall the new role be allowed to create more new roles? (y/n) <b>n</b></pre> <p>To create the same user joe using the server on host eden, port 5000, with attributes explicitly specified, taking a look at the underlying command:</p>
 <pre>$ <b>createuser -h eden -p 5000 -S -D -R -e joe</b>
CREATE ROLE joe NOSUPERUSER NOCREATEDB NOCREATEROLE INHERIT LOGIN;</pre> <p>To create the user joe as a superuser, and assign a password immediately:</p>
 <pre>$ <b>createuser -P -s -e joe</b>
Enter password for new role: <b>xyzzy</b>
Enter it again: <b>xyzzy</b>
CREATE ROLE joe PASSWORD 'SCRAM-SHA-256$4096:44560wPMLfjqiAzyPDZ/eQ==$4CA054rZlSFEq8Z3FEhToBTa2X6KnWFxFkPwIbKoDe0=:L/nbSZRCjp6RhOhKK56GoR1zibCCSePKshCJ9lnl3yw=' SUPERUSER CREATEDB CREATEROLE INHERIT LOGIN NOREPLICATION NOBYPASSRLS;</pre> <p>In the above example, the new password isn't actually echoed when typed, but we show what was typed for clarity. As you see, the password is encrypted before it is sent to the client.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dropuser/">dropuser</a></b>(1), CREATE ROLE (<b><a href="/docs/linux/man/7-create_role/">CREATE_ROLE</a></b>(7)), createrole_self_grant</p>
