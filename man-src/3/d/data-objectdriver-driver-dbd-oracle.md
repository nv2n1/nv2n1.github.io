---
title: "Data::ObjectDriver::Driver::DBD::Oracle(3)"
name: "data-objectdriver-driver-dbd-oracle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-driver-dbd-oracle/"
description: "Data::ObjectDriver::Driver::DBD::Oracle – Oracle Driver for Data::ObjectDriver"
---

<p>Data::ObjectDriver::Driver::DBD::Oracle – Oracle Driver for Data::ObjectDriver</p> <h2>DESCRIPTION</h2>
<p>This module overrides methods of the Data::ObjectDriver::Driver::DBD module with Oracle specific implementation.</p> <h2>NOTES</h2>
<p>Oracle doesn't support auto-increment, so before you use this feature, you should create a sequence and a trigger to work with it.</p>
<p>For example, you want field ID in table WINES be auto-increment, then create:</p>

<pre>    -- Create sequence
    CREATE SEQUENCE WINES_ID_SEQ
    MINVALUE 1
    MAXVALUE 999999999999999999999999999
    START WITH 1
    INCREMENT BY 1
    NOCACHE;
    -- Create trigger
    CREATE OR REPLACE TRIGGER WINES_ID_TR
      BEFORE INSERT ON WINES
      FOR EACH ROW
    BEGIN
      SELECT WINES_ID_SEQ.NEXTVAL INTO :NEW.ID FROM DUAL;
    END;
</pre> <h2>LICENSE</h2>
<p>This module is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>This module is copyright (c) 2009 Xiaoou Wu &lt;xiaoou.wu@oracle.com&gt;. All rights reserved.</p>
