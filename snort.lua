OME_NET = '192.168.187.129/24'
EXTERNAL_NET = '!$HOME_NET'






ips =
{
    mode = inline,
    rules = [[
        include /etc/snort/rules/local.rules
     ]]
}

