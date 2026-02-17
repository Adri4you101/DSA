class Solution {

    /**
     * @param Integer[] $nums
     * @param Integer $target
     * @return Integer[]
     */
    function twoSum($nums, $target) {
        $map = []; // valor => índice
        
        foreach ($nums as $i => $num) {
            
            $complement = $target - $num;
            
            // Si el complemento ya existe, hemos encontrado la solución
            if (isset($map[$complement])) {
                return [$map[$complement], $i];
            }
            
            // Guardamos el número actual en el mapa
            $map[$num] = $i;
        }
        
        return []; // por si no hay solución
    }
}