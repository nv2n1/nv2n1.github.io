---
title: "grass-dbf(1)"
name: "grass-dbf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grass-dbf/"
description: "grass-dbf(1) Linux manual page"
---

<h2>Defining the DBF driver</h2>

 The DBF driver is the default driver, in theory no user interaction is required. However, if the settings should be set back from a different to the DBF driver, the following step is required: 
 # keep single quotes: 
 db.connect driver=dbf database='$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/' 
 db.connect -p 
 The dbf/ subdirectory in the mapset must exist or must be created by the user.

<h2>Creating a DBF table</h2>

 Usually DBF tables are created by GRASS when generating a vector map with attributes (and using DBF as default attribute driver). 

 If a DBF table has to be created manually, db.execute can be used or a spreadsheet application. Also db.copy is sometimes useful as well as db.in.ogr to import external tables.

<h2>Supported SQL commands by DBF driver</h2>

 
 
&nbsp;&nbsp;ALTER TABLE table ADD&nbsp;[COLUMN]&nbsp;columndef 
 
&nbsp;&nbsp;ALTER TABLE table DROP COLUMN colname 
 
&nbsp;&nbsp;CREATE TABLE table&nbsp;(&nbsp;columndefs&nbsp;) 
 
&nbsp;&nbsp;DROP TABLE table 
 
&nbsp;&nbsp;SELECT columns FROM table 
 
&nbsp;&nbsp;SELECT columns FROM table WHERE condition 
 
&nbsp;&nbsp;DELETE FROM table 
 
&nbsp;&nbsp;DELETE FROM table WHERE condition 
 
&nbsp;&nbsp;INSERT INTO table VALUES&nbsp;(value1[,value2,...]) 
 
&nbsp;&nbsp;INSERT INTO table&nbsp;(&nbsp;column1[,column2,...]&nbsp;)&nbsp;VALUES&nbsp;(value1[,value2,...]) 
 
&nbsp;&nbsp;UPDATE table SET assignment1[,assignment2,...] 
 
&nbsp;&nbsp;UPDATE table SET assignment1[,assignment2,...]&nbsp;WHERE condition 

<h2>Operators available in conditions</h2>

 
 
&nbsp;&nbsp;&quot;=&quot;&nbsp;&nbsp;: equal 
 
&nbsp;&nbsp;&quot;&lt;&quot;&nbsp;&nbsp;: smaller than 
 
&nbsp;&nbsp;&quot;&lt;=&quot;&nbsp;: smaller/equal than 
 
&nbsp;&nbsp;&quot;&gt;&quot;&nbsp;&nbsp;: larger than 
 
&nbsp;&nbsp;&quot;&gt;=&quot;&nbsp;: larger/equal than 
 
&nbsp;&nbsp;&quot;&lt;&gt;&quot;&nbsp;: not equal 
 
&nbsp;&nbsp;&quot;~&quot;&nbsp;&nbsp;: Substring matching&nbsp;&nbsp;(non-standard SQL) 
 
&nbsp;&nbsp;&quot;%&quot;&nbsp;&nbsp;: Substring matching&nbsp;&nbsp;(limited functionality) 
 

 
&nbsp;Arithmetic expressions using constants and field values are allowed&nbsp; in condition clauses and in the RHS of assignments. Usual precedence rules and bracketing (using '(' and ')') are supported. Type conversion is performed if necessary (experimental). 

 
&nbsp;Aggregate functions&nbsp;(sum, count, min, max,...)&nbsp;are NOT currently supported&nbsp; in SELECT clauses. 

 
&nbsp;Mathematic functions&nbsp;(sin, cos, exp, log,...)&nbsp;are NOT currently supported&nbsp; in expressions. 

 
&nbsp;Conditions allow boolean expressions using the AND, OR and NOT operators,&nbsp; with the usual precedence rules. 

 
&nbsp;NULLs can be tested by&nbsp;'colname IS NULL'&nbsp;in conditions. The negation is&nbsp;'colname NOT NULL'.

<h2>ERROR MESSAGES</h2>

 An error message such as: 
 DBMI-DBF driver error: 
 SQL parser error: syntax error, unexpected DESC, expecting NAME processing 'DESC' 
 indicates that a column name corresponds to a reserved SQL word (here: 'DESC'). A different column name should be used. If this happens during import with <i>v.in.ogr</i>, the <i>cnames</i> parameter can be used to assign different column names on the fly.

<h2>SEE ALSO</h2>

 <i> db.connect, SQL support in GRASS GIS 
 DBF Specifications (Shapelib) </i> 

 <i>Last changed: $Date: 2007-07-18 16:10:27 +0200 (Wed, 18 Jul 2007) $</i> 
 Help Index
